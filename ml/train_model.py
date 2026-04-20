import os
import cv2
import numpy as np
import pickle
import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2, ResNet50, EfficientNetB0
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input as mob_pre
from tensorflow.keras.applications.resnet50 import preprocess_input as res_pre
from tensorflow.keras.applications.efficientnet import preprocess_input as eff_pre
from sklearn.svm import SVC
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.metrics import accuracy_score, classification_report

from typing import List

# Configuration
IMG_SIZE = 224
DATASET_PATH = "C:/gravity1/train"  # Pointing to the train directory
MODEL_SAVE_PATH = "ml/model.pkl"
CLASS_NAMES_SAVE_PATH = "ml/class_names.pkl"
MAX_IMAGES_PER_CLASS = 50 # Adjust based on memory/speed needs used for both train and val split

def apply_clahe(img):
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=3.0)
    l = clahe.apply(l)
    img = cv2.merge((l,a,b))
    return cv2.cvtColor(img, cv2.COLOR_LAB2BGR)

def load_data(folder, max_images):
    X, y = [], []
    class_names = sorted(os.listdir(folder))
    for idx, cls in enumerate(class_names):
        cls_path = os.path.join(folder, cls)
        if not os.path.isdir(cls_path):
            continue
        
        images: List[str] = [f for f in os.listdir(cls_path) if f.lower().endswith(('.jpg','.png','.jpeg'))]
        # Shuffle to get random selection if we limit
        # In production, use full dataset. Limiting here for speed/demo.
        images = images[:max_images] 
        
        print(f"Loading {cls}: {len(images)}")
        for f in images:
            try:
                img_path = os.path.join(cls_path, f)
                img = cv2.imread(img_path)
                if img is None: continue
                img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
                img = apply_clahe(img)
                X.append(img)
                y.append(idx)
            except Exception as e:
                print(f"Error loading {f}: {e}")
                
    return np.array(X), np.array(y), class_names

def build_extractor(model):
    model.trainable = False
    return tf.keras.Model(model.input, model.output)

def extract_features(X):
    # Load Models
    print("Loading Feature Extractors...")
    mobilenet = build_extractor(MobileNetV2(weights="imagenet", include_top=False, pooling="avg", input_shape=(IMG_SIZE, IMG_SIZE, 3)))
    resnet = build_extractor(ResNet50(weights="imagenet", include_top=False, pooling="avg", input_shape=(IMG_SIZE, IMG_SIZE, 3)))
    efficientnet = build_extractor(EfficientNetB0(weights="imagenet", include_top=False, pooling="avg", input_shape=(IMG_SIZE, IMG_SIZE, 3)))

    print("Extracting features (MobileNet)...")
    Xm = mobilenet.predict(mob_pre(X.copy().astype(np.float32)), batch_size=32, verbose=1)
    
    print("Extracting features (ResNet)...")
    Xr = resnet.predict(res_pre(X.copy().astype(np.float32)), batch_size=32, verbose=1)
    
    print("Extracting features (EfficientNet)...")
    Xe = efficientnet.predict(eff_pre(X.copy().astype(np.float32)), batch_size=32, verbose=1)
    
    print("Fusing features...")
    fused = np.concatenate([Xm, Xr, Xe], axis=1)
    return fused

def main():
    print("1. Loading Data...")
    X, y, class_names = load_data(DATASET_PATH, MAX_IMAGES_PER_CLASS)
    
    if len(X) == 0:
        print("No images found! Check path:", DATASET_PATH)
        return

    print(f"Loaded {len(X)} images from {len(class_names)} classes.")

    # Split Data
    print("2. Splitting Data...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    # Feature Extraction
    print("3. Extracting Features...")
    # To save memory, we extract separately. 
    # Note: If memory is an issue, we should batch this or use a generator.
    X_train_fused = extract_features(X_train)
    X_test_fused = extract_features(X_test)

    # Training SVM
    print("4. Training SVM...")
    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("pca", PCA(n_components=0.95)), # Slightly reduced to 0.95 for speed/efficiency
        ("svm", SVC(probability=True, kernel='rbf'))
    ])
    
    # Grid Search (Simplified for speed)
    params = {
        "svm__C": [10, 100],
        "svm__gamma": ["scale"]
    }
    
    grid = GridSearchCV(pipe, params, cv=3, n_jobs=-1, verbose=2)
    grid.fit(X_train_fused, y_train)
    
    best_model = grid.best_estimator_
    print(f"Best Params: {grid.best_params_}")

    # Evaluation
    print("5. Evaluating...")
    pred = best_model.predict(X_test_fused)
    acc = accuracy_score(y_test, pred)
    print(f"\n FINAL ACCURACY: {acc:.4f}")
    print(classification_report(y_test, pred, target_names=class_names))

    # Save Model
    print("6. Saving Model...")
    with open(MODEL_SAVE_PATH, 'wb') as f:
        pickle.dump(best_model, f)
    
    with open(CLASS_NAMES_SAVE_PATH, 'wb') as f:
        pickle.dump(class_names, f)
        
    print(f"Model saved to {MODEL_SAVE_PATH}")
    print(f"Class names saved to {CLASS_NAMES_SAVE_PATH}")

if __name__ == "__main__":
    main()
