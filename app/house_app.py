import streamlit as st
import pandas as pd
import joblib
import os

# ==============================
# Load Model & Encoder (SAFE WAY)
# ==============================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model_path = os.path.join(BASE_DIR, "model", "random_forest_model.pkl")
encoder_path = os.path.join(BASE_DIR, "model", "label_encoder.pkl")

model = joblib.load(model_path)
encoder = joblib.load(encoder_path)

# ==============================
# App UI
# ==============================

st.set_page_config(page_title="House Price Predictor", layout="centered")

st.title("🏠 House Price Prediction App")
st.write("Predict house prices in Kenya using Machine Learning")

# ==============================
# User Inputs
# ==============================

location = st.selectbox("Location", ["Nairobi", "Mombasa", "Kisumu"])
bedrooms = st.number_input("Number of Bedrooms", min_value=1, max_value=10, value=2)
bathrooms = st.number_input("Number of Bathrooms", min_value=1, max_value=10, value=1)
size = st.number_input("Size (square meters)", min_value=10, max_value=1000, value=100)

# ==============================
# Prediction
# ==============================

if st.button("Predict Price"):

    # Encode location
    location_encoded = encoder.transform([location])[0]

    # Create input dataframe
    input_data = pd.DataFrame({
        "location": [location_encoded],
        "bedrooms": [bedrooms],
        "bathrooms": [bathrooms],
        "size": [size]
    })

    # Make prediction
    prediction = model.predict(input_data)[0]

    # Display result
    st.success(f"💰 Estimated Price: KES {prediction:,.2f}")