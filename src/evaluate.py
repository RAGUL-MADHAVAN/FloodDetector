# src/evaluate.py
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from sklearn.metrics import classification_report, confusion_matrix
import numpy as np
import os

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "flood_model.keras")
# Update TEST_DIR to point to the correct folder
TEST_DIR = os.path.join(BASE_DIR, "data", "dataset", "test")
print("Using test directory:", TEST_DIR)

# Image settings
IMG_SIZE = (224,224)
BATCH_SIZE = 16

# Load model
print("Loading model...")
model = tf.keras.models.load_model(MODEL_PATH)

# Data generator for test set (no augmentation, just rescale)
test_datagen = ImageDataGenerator(rescale=1.0/255)

# Create test generator
test_generator = test_datagen.flow_from_directory(
    TEST_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="binary",
    shuffle=False
)

# Predict
print("Running predictions...")
Y_pred = model.predict(test_generator, verbose=1)
y_pred = (Y_pred > 0.5).astype("int32").flatten()

# True labels
y_true = test_generator.classes

# Evaluation metrics
print("\nClassification Report:")
print(classification_report(y_true, y_pred, target_names=list(test_generator.class_indices.keys())))

print("\nConfusion Matrix:")
print(confusion_matrix(y_true, y_pred))
