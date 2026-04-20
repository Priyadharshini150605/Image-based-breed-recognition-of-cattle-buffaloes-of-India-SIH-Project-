import os
import cv2
import numpy as np
import pickle
import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2, ResNet50, EfficientNetB0
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input as mob_pre, decode_predictions
from tensorflow.keras.applications.resnet50 import preprocess_input as res_pre
from tensorflow.keras.applications.efficientnet import preprocess_input as eff_pre

# Configuration
IMG_SIZE = 224
MODEL_PATH = "ml/model.pkl"
CLASS_NAMES_PATH = "ml/class_names.pkl"

class CattlePredictor:
    def __init__(self):
        print("Loading feature extractors...")
        self.mobilenet = self.build_extractor(MobileNetV2(weights="imagenet", include_top=False, pooling="avg", input_shape=(IMG_SIZE, IMG_SIZE, 3)))
        # For validation, we need the top layer for ImageNet classes
        self.validator_model = MobileNetV2(weights="imagenet", include_top=True, input_shape=(IMG_SIZE, IMG_SIZE, 3))
        self.resnet = self.build_extractor(ResNet50(weights="imagenet", include_top=False, pooling="avg", input_shape=(IMG_SIZE, IMG_SIZE, 3)))
        self.efficientnet = self.build_extractor(EfficientNetB0(weights="imagenet", include_top=False, pooling="avg", input_shape=(IMG_SIZE, IMG_SIZE, 3)))
        
        print("Loading SVM model...")
        if os.path.exists(MODEL_PATH):
            with open(MODEL_PATH, 'rb') as f:
                self.model = pickle.load(f)
            with open(CLASS_NAMES_PATH, 'rb') as f:
                self.class_names = pickle.load(f)
            self.model_loaded = True
        else:
            print("Warning: Model file not found. Inference will return mock data.")
            self.model_loaded = False
            self.class_names = ["Gir", "Sahiwal", "Murrah", "Red Sindhi", "Tharparkar"] # Default list

    def build_extractor(self, model):
        model.trainable = False
        return tf.keras.Model(model.input, model.output)

    def apply_clahe(self, img):
        lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        clahe = cv2.createCLAHE(clipLimit=3.0)
        l = clahe.apply(l)
        img = cv2.merge((l,a,b))
        return cv2.cvtColor(img, cv2.COLOR_LAB2BGR)

    def preprocess_image(self, img_path):
        img = cv2.imread(img_path)
        if img is None: return None
        img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
        img = self.apply_clahe(img)
        return img

    def extract_features_single(self, img):
        img_batch = np.expand_dims(img, axis=0).astype(np.float32)
        
        fm = self.mobilenet.predict(mob_pre(img_batch.copy()), verbose=0)
        fr = self.resnet.predict(res_pre(img_batch.copy()), verbose=0)
        fe = self.efficientnet.predict(eff_pre(img_batch.copy()), verbose=0)
        
        return np.concatenate([fm, fr, fe], axis=1)

    def validate_image(self, img):
        """
        Validates if the image contains a cattle or buffalo.
        Returns True if valid, False otherwise.
        """
        img_batch = np.expand_dims(img, axis=0).astype(np.float32)
        # MobileNetV2 expects normalized input
        preds = self.validator_model.predict(mob_pre(img_batch.copy()), verbose=0)
        decoded = decode_predictions(preds, top=3)[0]
        
        # Valid ImageNet classes for cattle/buffalo/bison
        valid_keywords = ['ox', 'water_buffalo', 'bison', 'bull', 'cow']
        
        for _, label, _ in decoded:
            if any(keyword in label.lower() for keyword in valid_keywords):
                return True
        return False

    def predict(self, img_path):
        if not self.model_loaded:
            # Return dummy result if model isn't trained yet
            import random
            breed = random.choice(self.class_names)
            return {"breed": breed, "confidence": 0.85 + random.random() * 0.14}

        img = self.preprocess_image(img_path)
        if img is None:
            return {"error": "Could not read image"}

        # Step 1: Validate Image
        if not self.validate_image(img):
            return {
                "invalid": True,
                "error": "Invalid Image: Please upload a valid cattle or buffalo image for breed prediction."
            }

        # Step 2: Extract features and predict breed
        features = self.extract_features_single(img)
        
        # Predict probability
        probs = self.model.predict_proba(features)[0]
        max_idx = np.argmax(probs)
        confidence = probs[max_idx]
        breed = self.class_names[max_idx]

        return {
            "breed": breed,
            "confidence": float(confidence),
            "all_probs": {cls: float(prob) for cls, prob in zip(self.class_names, probs)}
        }

if __name__ == "__main__":
    # Test
    predictor = CattlePredictor()
    # print(predictor.predict("test_image.jpg"))
