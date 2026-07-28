import streamlit as st
import pandas as pd
import pickle

st.title("Crop Recommendation App")

with open("crop_model.pkl", "rb") as f:
    model = pickle.load(f)

features = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']

st.subheader("Enter Soil & Weather Details")
n = st.number_input("Nitrogen (N)", min_value=0, max_value=200, value=90)
p = st.number_input("Phosphorus (P)", min_value=0, max_value=200, value=42)
k = st.number_input("Potassium (K)", min_value=0, max_value=200, value=43)
temperature = st.number_input("Temperature (°C)", value=20.0)
humidity = st.number_input("Humidity (%)", value=80.0)
ph = st.number_input("pH Value", value=6.5)
rainfall = st.number_input("Rainfall (mm)", value=200.0)

if st.button("Predict Crop"):
    input_data = pd.DataFrame([[n, p, k, temperature, humidity, ph, rainfall]],columns=features)
    prediction = model.predict(input_data)[0]
    st.success(f"Recommended Crop: {prediction}")
