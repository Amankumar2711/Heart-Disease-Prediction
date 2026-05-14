import streamlit as st
import pickle
import numpy as np

# load model

model=pickle.load(open("heart_model.pkl","rb"))

st.title("Heart Disease Prediction System")

st.write("Enter patient details")

age=st.number_input("Age")

sex=st.selectbox(
    "Sex",
    ["Female","Male"]
)

cp=st.number_input("Chest Pain Type")

trestbps=st.number_input(
    "Resting Blood Pressure"
)

chol=st.number_input(
    "Cholesterol"
)

fbs=st.number_input(
    "Fasting Blood Sugar"
)

restecg=st.number_input(
    "Rest ECG"
)

thalach=st.number_input(
    "Maximum Heart Rate"
)

exang=st.number_input(
    "Exercise induced angina"
)

oldpeak=st.number_input(
    "Old Peak"
)

slope=st.number_input(
    "Slope"
)

ca=st.number_input(
    "Major vessels"
)

thal=st.number_input(
    "Thal"
)

sex_value=1 if sex=="Male" else 0

input_data=np.array([[

age,
sex_value,
cp,
trestbps,
chol,
fbs,
restecg,
thalach,
exang,
oldpeak,
slope,
ca,
thal

]])

if st.button("Predict"):

    prediction=model.predict(input_data)

    if prediction[0]==1:

        st.error(
            "Heart disease detected"
        )

    else:

        st.success(
            "No heart disease"
        )