# src/infer.py
"""
Batch inference script for flood detection.
Processes multiple images from a directory and outputs predictions.
"""

import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
import os
from pathlib import Path
import pandas as pd
from datetime import datetime

# Paths
BASE_DIR = Path(__file__).parent.parent
MODEL_PATH = BASE_DIR / "models" / "flood_model.keras"

# Image settings
IMG_SIZE = (224, 224)

def load_model():
    """Load the trained model."""
    print("Loading model...")
    model = tf.keras.models.load_model(MODEL_PATH)
    print("Model loaded successfully!")
    return model

def preprocess_image(img_path):
    """Load and preprocess a single image."""
    img = image.load_img(img_path, target_size=IMG_SIZE)
    img_array = image.img_to_array(img)
    img_array = img_array / 255.0  # Rescale
    img_array = np.expand_dims(img_array, axis=0)  # Add batch dimension
    return img_array

def predict_image(model, img_path):
    """
    Make a prediction on a single image.
    
    Returns:
        tuple: (predicted_class, confidence)
    """
    img_array = preprocess_image(img_path)
    pred = model.predict(img_array, verbose=0)
    prob_no_flood = float(pred[0])
    
    if prob_no_flood > 0.5:
        label = "No Flood"
        confidence = prob_no_flood
    else:
        label = "Flood"
        confidence = 1 - prob_no_flood
    
    return label, confidence

def batch_predict(model, input_dir, output_csv=None):
    """
    Run predictions on all images in a directory.
    
    Args:
        model: Loaded Keras model
        input_dir: Directory containing images
        output_csv: Optional path to save results as CSV
    
    Returns:
        DataFrame with predictions
    """
    input_path = Path(input_dir)
    valid_extensions = {'.jpg', '.jpeg', '.png', '.bmp'}
    
    # Find all images
    image_files = [
        f for f in input_path.rglob("*") 
        if f.suffix.lower() in valid_extensions
    ]
    
    if not image_files:
        print(f"No images found in {input_dir}")
        return None
    
    print(f"Found {len(image_files)} images. Processing...")
    
    results = []
    for idx, img_path in enumerate(image_files, 1):
        try:
            label, confidence = predict_image(model, img_path)
            results.append({
                'image_path': str(img_path),
                'prediction': label,
                'confidence': f"{confidence:.4f}"
            })
            print(f"[{idx}/{len(image_files)}] {img_path.name}: {label} ({confidence:.4f})")
        except Exception as e:
            print(f"Error processing {img_path}: {e}")
            results.append({
                'image_path': str(img_path),
                'prediction': 'ERROR',
                'confidence': 'N/A'
            })
    
    # Create DataFrame
    df = pd.DataFrame(results)
    
    # Save to CSV if requested
    if output_csv:
        df.to_csv(output_csv, index=False)
        print(f"\nResults saved to {output_csv}")
    
    # Print summary
    print("\n" + "="*50)
    print("SUMMARY")
    print("="*50)
    print(df['prediction'].value_counts())
    
    return df

def main():
    """Main function for batch inference."""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python infer.py <image_directory> [output_csv]")
        print("\nExample:")
        print("  python infer.py ../data/test_images")
        print("  python infer.py ../data/test_images results.csv")
        sys.exit(1)
    
    input_dir = sys.argv[1]
    output_csv = sys.argv[2] if len(sys.argv) > 2 else None
    
    # Load model
    model = load_model()
    
    # Run batch predictions
    batch_predict(model, input_dir, output_csv)

if __name__ == "__main__":
    main()
