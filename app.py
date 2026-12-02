# Streamlit documentation used as a reference for
# creating the interface, sliders, and buttons.
# https://docs.streamlit.io/get-started/fundamentals/main-concepts

import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Breast Cancer Prediction",
                   layout="wide")

# Load the trained Random Forest model
model = joblib.load("model.pkl")

# Application title and description
st.title("Breast Cancer Prediction")

st.write("Enter the following feature values to predict "
         "whether a breast cancer sample is benign or malignant.")

# User input features
# Organize input features into three columns
col1, col2, col3 = st.columns(3)

with col1:
    clump = st.slider("Clump Thickness", 1, 10, 1)
    cell_size = st.slider("Uniformity of Cell Size", 1, 10, 1)
    cell_shape = st.slider("Uniformity of Cell Shape", 1, 10, 1)

with col2:
    adhesion = st.slider("Marginal Adhesion", 1, 10, 1)
    epithelial = st.slider("Single Epithelial Cell Size", 1, 10, 1)
    nuclei = st.slider("Bare Nuclei", 1, 10, 1)

with col3:
    chromatin = st.slider("Bland Chromatin", 1, 10, 1)
    nucleoli = st.slider("Normal Nucleoli", 1, 10, 1)
    mitoses = st.slider("Mitoses", 1, 10, 1)

# Used AI assistance to help structure the user inputs
# into a DataFrame compatible with our trained model.
# Convert user inputs into a DataFrame
input_data = pd.DataFrame({
    "Clump Thickness": [clump],
    "Uniformity of Cell Size": [cell_size],
    "Uniformity of Cell Shape": [cell_shape],
    "Marginal Adhesion": [adhesion],
    "Single Epithelial Cell Size": [epithelial],
    "Bare Nuclei": [nuclei],
    "Bland Chromatin": [chromatin],
    "Normal Nucleoli": [nucleoli],
    "Mitoses": [mitoses]
})

# Generate a prediction when the button is pressed
if st.button("Predict"):
    prediction = model.predict(input_data)

    if prediction[0] == 2:
        st.success("Prediction: Benign")
    else:
        st.error("Prediction: Malignant")

# Educational disclaimer
st.caption("This application is for educational purposes only "
           "and is not intended for clinical diagnosis.")