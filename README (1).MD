# CNN Assignments - Deep Learning

This repository contains solutions for CNN-based assignments (Q8, Q9, Q10) including **MNIST, custom image dataset, and Chest X-ray Pneumonia classifier**. The repository is structured for easy use and Streamlit deployment.

---

## 📂 Repository Structure

ChestXray-CNN-Assignment/
├── .gitignore # Ignore virtual environment, checkpoints, etc.
├── README.md # This file
├── requirements.txt # Python dependencies
├── app.py # Streamlit app for Chest X-ray classification
├── pneumonia_cnn.h5 # Trained CNN model (optional, can download)
├── Q8_PyTorch_MNIST.ipynb # PyTorch CNN on MNIST
├── Q9_Keras_CustomDataset.ipynb # Custom ImageDataGenerator CNN
├── Q10_Streamlit_CNN.ipynb # Training + Streamlit workflow
└── dataset/ (optional) # Small sample datasets (optional)


---

## 📦 Dependencies

Python 3.8+ is required. Install dependencies:

```bash
pip install -r requirements.txt


requirements.txt includes:

tensorflow
keras
torch
torchvision
numpy
pillow
scipy
streamlit
matplotlib

📝 Assignment Details
Q8: PyTorch MNIST CNN

CNN trained on MNIST dataset

Includes:

Model definition

Data loaders

Training loop

Accuracy evaluation

Q9: Keras Custom Image Dataset

Preprocessed custom images using ImageDataGenerator

Defined CNN model

Includes:

Training and validation generators

Model architecture

Training and evaluation

Q10: Chest X-ray Pneumonia Detector

End-to-end CNN model for classifying chest X-ray images as Normal or Pneumonia

Includes:

Data preparation & preprocessing

CNN model training

Model saving (pneumonia_cnn.h5)

Streamlit web app deployment (app.py)

🗂 Dataset Instructions

1. MNIST / FashionMNIST

Downloaded automatically using PyTorch / Keras APIs

2. Custom Dataset for Q9

Folder structure:

dataset/train/
├── class1/
├── class2/
...


Images go inside their respective class folders

3. Chest X-ray Dataset for Q10

Download Kaggle dataset: Chest X-ray Pneumonia

Extract and structure as:

chest_xray/
├── train/
│   ├── NORMAL/
│   └── PNEUMONIA/
├── val/            # optional
│   ├── NORMAL/
│   └── PNEUMONIA/
└── test/           # optional
    ├── NORMAL/
    └── PNEUMONIA/


Update paths in your code accordingly

🚀 Running the Streamlit App (Q10)

Make sure the trained model pneumonia_cnn.h5 is in the same folder as app.py

Activate your virtual environment:

.venv\Scripts\activate  # Windows
# or
source .venv/bin/activate  # Linux/Mac


Run the app:

streamlit run app.py


Browser will open → Upload X-ray image → Get prediction

⚡ Notes / Tips

Do not commit .venv, checkpoints, or large datasets

Small sample images can be included for testing

All images must be inside class-specific subfolders for flow_from_directory

-- Deep Learning CNN Assignments-- 