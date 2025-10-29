# prediction.py
import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
import sys
import os
import matplotlib.pyplot as plt

# Check if an image path was provided
if len(sys.argv) < 2:
    print("Usage: python prediction.py <image_path>")
    sys.exit(1)

img_path = sys.argv[1]

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "flood_model.keras")

# Load model
print("Loading model...")
model = tf.keras.models.load_model(MODEL_PATH)
print("Model loaded!")

# Image settings
IMG_SIZE = (224, 224)  # Make sure it matches your trained model input size

# Load and preprocess image
img = image.load_img(img_path, target_size=IMG_SIZE)
img_array = image.img_to_array(img)
img_array = img_array / 255.0  # rescale
img_array = np.expand_dims(img_array, axis=0)  # batch dimension

# Predict
pred = model.predict(img_array)
prob_no_flood = float(pred[0])
if prob_no_flood > 0.5:
    label = "No Flood"
    prob = prob_no_flood
else:
    label = "Flood"
    prob = 1 - prob_no_flood   # probability of flood
print(f"Prediction: {label}")
print(f"Probability of {label}: {prob:.6f}")




# Show image with predicted label
plt.imshow(img)
plt.title(f"{label} ({prob:.2f})")
plt.axis('off')
plt.show()
