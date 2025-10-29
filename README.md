# 🌊 Flood Detection System

A deep learning-based image classification system that detects flood conditions in images using transfer learning with MobileNetV2. Achieves **97% accuracy** on real-world flood detection tasks.

[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![TensorFlow](https://img.shields.io/badge/tensorflow-2.13+-orange.svg)](https://www.tensorflow.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## 📋 Overview

This project uses a convolutional neural network to classify images as either "flood" or "no_flood". The model is built using TensorFlow/Keras with MobileNetV2 as the base architecture for transfer learning.

## ✨ Features

- **Transfer Learning**: Leverages pre-trained MobileNetV2 on ImageNet
- **Binary Classification**: Detects presence of flooding in images
- **Data Augmentation**: Improves model generalization with augmented training data
- **Class Imbalance Handling**: Uses computed class weights for balanced training
- **Model Evaluation**: Includes comprehensive evaluation metrics (confusion matrix, classification report)
- **Easy Prediction**: Simple command-line interface for single image predictions
- **Dataset Validation**: Tools to check and clean corrupted images

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/flood_detector.git
cd flood_detector
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Dataset Setup

**Note:** The dataset is NOT included in this repository due to size (~500MB, 4,854 images).

#### Option 1: Download from Kaggle (Recommended)

This project uses a flood detection dataset from Kaggle:

1. Go to [Kaggle](https://www.kaggle.com/datasets) and search for "flood image dataset"
2. Download and extract the images
3. Place them in the `data/` directory following the structure below

**Recommended datasets:**
- Search for "flood detection" or "flood classification" datasets on Kaggle
- Look for datasets with 1000+ images for best results

#### Option 2: Use Your Own Dataset

Collect flood and non-flood images and organize them according to the structure below.

#### Dataset Structure

Organize your dataset in the following structure:
```
data/
├── dataset/
│   ├── train/
│   │   ├── flood/
│   │   └── no_flood/
│   ├── val/
│   │   ├── flood/
│   │   └── no_flood/
│   └── test/
│       ├── flood/
│       └── no_flood/
└── raw/
```

## 🎯 Quick Start

### Step 1: Activate Virtual Environment

```powershell
# On Windows:
.\venv\Scripts\Activate.ps1

# On Linux/Mac:
source venv/bin/activate
```

### Step 2: View Dataset Statistics

Check your dataset distribution:
```bash
python src\dataset_stats.py
```

**Expected output:**
```
TRAIN: 3395 images (2693 flood, 702 no_flood)
VAL: 727 images (577 flood, 150 no_flood)  
TEST: 732 images (582 flood, 150 no_flood)
```

### Step 3: Check Dataset Integrity (Optional)

Verify and remove corrupted images:
```bash
python src\check_dataset.py
```

### Step 4: Train the Model

Train the flood detection model:
```bash
python src\train.py
```

**Training parameters:**
- Image size: 224×224
- Batch size: 16
- Epochs: 10 (increase to 30-50 for better results)
- Learning rate: 1e-4
- Optimizer: Adam with class weights

**Training time:** ~30-60 minutes on CPU, ~10-15 minutes on GPU

### Step 5: Evaluate Model Performance

Test the trained model:
```bash
python src\evaluate.py
```

**Output includes:**
- Precision, Recall, F1-Score per class
- Overall accuracy
- Confusion matrix

### Step 6: Make Predictions

#### Single Image Prediction

```bash
python prediction.py data\dataset\test\flood\1000.png
```

The script will:
- Load the trained model
- Process the image
- Display prediction with confidence
- Show the image with the label

#### Batch Prediction

Process multiple images at once:
```bash
python src\infer.py data\test_images\ results.csv
```

**Output:**
- CSV file with predictions
- Summary statistics
- Processing progress

## 🏗️ Project Structure

```
flood_detector/
│
├── data/                   # Dataset directory
│   ├── dataset/           # Processed dataset (train/val/test)
│   └── raw/               # Raw unprocessed data
│
├── models/                # Saved trained models
│   └── flood_model.keras  # Trained model (11.5 MB) - NOT in Git
│
├── src/                   # Source code
│   ├── train.py           # Model training script
│   ├── evaluate.py        # Model evaluation script  
│   ├── infer.py           # Batch inference script
│   ├── check_dataset.py   # Dataset validation utility
│   └── dataset_stats.py   # Display dataset statistics
│
├── logs/                  # Training logs
├── notebooks/             # Jupyter notebooks
│
├── prediction.py          # Single image prediction
├── requirements.txt       # Python dependencies
├── .gitignore            # Git exclusions
├── LICENSE               # MIT License
└── README.md             # This file
```

## 🧠 Model Architecture

- **Base Model**: MobileNetV2 (pre-trained on ImageNet, frozen)
- **Custom Layers**:
  - GlobalAveragePooling2D
  - Dense (128 units, ReLU)
  - Dropout (0.3)
  - Dense (1 unit, Sigmoid) - Output layer
- **Loss Function**: Binary Crossentropy
- **Optimizer**: Adam

## 📊 Data Augmentation

Training images undergo the following augmentations:
- Rotation (up to 20°)
- Width/Height shift (10%)
- Shear transformation (10%)
- Zoom (10%)
- Horizontal flip
- Rescaling (normalization to 0-1)

## 🔧 Configuration

Key parameters in `src/train.py`:
```python
IMG_HEIGHT = 224
IMG_WIDTH = 224
BATCH_SIZE = 16
EPOCHS = 10
LR = 1e-4
```

## 📈 Performance

This model achieves excellent results on the test set:

| Metric | Flood | No Flood | Overall |
|--------|-------|----------|---------|
| **Precision** | 99% | 90% | - |
| **Recall** | 97% | 96% | - |
| **F1-Score** | 98% | 93% | - |
| **Accuracy** | - | - | **97%** |

**Confusion Matrix:**
- True Positives (Flood): 566/582
- True Negatives (No Flood): 144/150
- False Positives: 6
- False Negatives: 16

You can evaluate your own trained model using `src/evaluate.py`

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- MobileNetV2 architecture from TensorFlow/Keras Applications
- Transfer learning approach for efficient training on small datasets
- ImageNet pre-trained weights

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

## ❓ FAQ & Troubleshooting

### Where is the dataset?
The dataset is **not included** due to size (~500MB). Download from Kaggle or use your own images.

### Where is the trained model?
The model file (11.5 MB) is **not included** in Git. You must train it yourself using `python src\train.py`.

### FileNotFoundError when running prediction?
Make sure:
1. Virtual environment is activated
2. File path is correct (use `\\` on Windows)
3. Image file actually exists in that location

Example working command:
```bash
python prediction.py data\dataset\test\flood\1000.png
```

### Out of Memory error during training?
Reduce `BATCH_SIZE` in `src/train.py`:
```python
BATCH_SIZE = 8  # or even 4
```

### Model accuracy is low?
Try:
- Increase `EPOCHS` to 30-50
- Add more training data
- Check data quality and labels
- Fine-tune by unfreezing some base layers

### TensorFlow not found?
Activate virtual environment first:
```bash
.\venv\Scripts\Activate.ps1  # Windows
source venv/bin/activate     # Linux/Mac
```

## 🌐 Additional Resources

- [TensorFlow Documentation](https://www.tensorflow.org/api_docs)
- [MobileNetV2 Paper](https://arxiv.org/abs/1801.04381)
- [Transfer Learning Guide](https://www.tensorflow.org/tutorials/images/transfer_learning)
- [Kaggle Datasets](https://www.kaggle.com/datasets)
