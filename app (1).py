# app.py

import streamlit as st
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
from PIL import Image

# Title
st.title("🫁 Chest X-ray Pneumonia Detector")

# Load trained model
model = load_model("pneumonia_cnn.h5")  # jo model save kiya tha

# File uploader
uploaded_file = st.file_uploader("Upload a Chest X-ray image", type=["jpg","png","jpeg"])

if uploaded_file:
    # Display uploaded image
    img = Image.open(uploaded_file).convert('RGB')
    st.image(img, caption="Uploaded X-ray", use_column_width=True)

    # Preprocess image
    img = img.resize((224,224))  # match your CNN input size
    img_array = image.img_to_array(img)/255.0
    img_array = np.expand_dims(img_array, axis=0)

    # Prediction
    pred = model.predict(img_array)[0][0]

    # Output
    if pred > 0.5:
        st.error("🩺 Prediction: PNEUMONIA")
    else:
        st.success("✅ Prediction: NORMAL")
