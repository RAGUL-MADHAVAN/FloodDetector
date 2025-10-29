# Setup Guide

This guide will help you set up the Flood Detection System on your machine.

## Prerequisites

- **Python 3.8+** installed on your system
- **pip** package manager
- **Git** (for cloning the repository)
- At least **2GB of free disk space** (for dependencies and model)

## Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/flood_detector.git
cd flood_detector
```

### 2. Create Virtual Environment

It's highly recommended to use a virtual environment to avoid dependency conflicts.

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This will install:
- TensorFlow 2.13+
- NumPy, Pandas, Matplotlib
- Scikit-learn
- Pillow
- OpenCV

### 4. Prepare Dataset

#### Option A: Use Your Own Dataset

Organize your images in the following structure:

```
data/
└── dataset/
    ├── train/
    │   ├── flood/          # Training images with floods
    │   └── no_flood/       # Training images without floods
    ├── val/
    │   ├── flood/          # Validation images with floods
    │   └── no_flood/       # Validation images without floods
    └── test/
        ├── flood/          # Test images with floods
        └── no_flood/       # Test images without floods
```

**Recommended dataset split:**
- Training: 70-80% of images
- Validation: 10-15% of images
- Testing: 10-15% of images

#### Option B: Download Pre-collected Dataset

If you have a pre-collected dataset, place it in the `data/raw/` directory and use the appropriate preparation scripts.

### 5. Verify Dataset

Check your dataset for corrupted images:

```bash
cd src
python check_dataset.py
```

This will identify and optionally remove any corrupted image files.

### 6. Train the Model

Train the flood detection model:

```bash
cd src
python train.py
```

**Training Parameters:**
- **Epochs**: 10 (increase to 30-50 for better results)
- **Batch Size**: 16
- **Image Size**: 224x224
- **Learning Rate**: 1e-4

Training will:
1. Load and augment images
2. Use MobileNetV2 transfer learning
3. Apply class balancing
4. Save the model to `models/flood_model.keras`

**Expected training time:** 10-30 minutes (depending on dataset size and hardware)

### 7. Evaluate Model Performance

Test the trained model:

```bash
cd src
python evaluate.py
```

This will output:
- Accuracy, Precision, Recall, F1-Score
- Confusion Matrix
- Per-class performance metrics

### 8. Make Predictions

#### Single Image Prediction

```bash
python prediction.py path/to/image.jpg
```

#### Batch Prediction

```bash
cd src
python infer.py ../data/test_images/ results.csv
```

## Common Issues

### Issue: TensorFlow Installation Fails

**Solution:**
- Ensure Python version is 3.8-3.11
- Try: `pip install tensorflow==2.13.0`
- For Apple Silicon Macs: `pip install tensorflow-macos`

### Issue: CUDA/GPU Not Detected

**Solution:**
- Install CUDA toolkit and cuDNN
- Or use CPU version: Training will be slower but functional

### Issue: Out of Memory

**Solution:**
- Reduce `BATCH_SIZE` in `src/train.py` (try 8 or 4)
- Close other applications
- Use a smaller dataset for initial testing

### Issue: Low Accuracy

**Solutions:**
- Increase training epochs (30-50)
- Add more training data
- Check data quality and labeling
- Try unfreezing base model layers for fine-tuning

## Customization

### Adjust Training Parameters

Edit `src/train.py`:

```python
EPOCHS = 30           # Increase for better training
BATCH_SIZE = 16       # Reduce if out of memory
LR = 1e-4            # Learning rate
```

### Fine-tune the Model

To fine-tune all layers (after initial training):

```python
# In train.py, replace:
for layer in base_model.layers:
    layer.trainable = False

# With:
for layer in base_model.layers:
    layer.trainable = True
```

Then reduce learning rate: `LR = 1e-5`

## Next Steps

1. **Improve the model**: Collect more diverse data
2. **Deploy**: Create a web API using Flask or FastAPI
3. **Mobile app**: Use TensorFlow Lite for mobile deployment
4. **Real-time detection**: Integrate with video streams

## Getting Help

- Check the [README.md](README.md) for general information
- Open an issue on GitHub for bugs or questions
- Review the code comments for implementation details

## System Requirements

### Minimum
- **CPU**: Dual-core processor
- **RAM**: 4GB
- **Storage**: 2GB free space
- **OS**: Windows 10, macOS 10.13+, Ubuntu 18.04+

### Recommended
- **CPU**: Quad-core processor or better
- **RAM**: 8GB or more
- **GPU**: NVIDIA GPU with CUDA support (for faster training)
- **Storage**: 10GB free space (for larger datasets)
