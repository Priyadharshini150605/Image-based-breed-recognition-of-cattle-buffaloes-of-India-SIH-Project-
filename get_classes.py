from tensorflow.keras.applications.mobilenet_v2 import decode_predictions
import numpy as np

# Create a dummy batch of 1000 predictions where each class is 1.0 once
preds = np.eye(1000)
decoded = decode_predictions(preds, top=1)

with open('imagenet_classes.txt', 'w') as f:
    for i, d in enumerate(decoded):
        class_id, class_name, score = d[0]
        f.write(f"{i}: {class_name}\n")
