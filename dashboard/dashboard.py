import streamlit as st
import pandas as pd
import joblib

st.title("Customer Churn Prediction Dashboard")

# Load model
model = joblib.load("models/churn_model.pkl")
scaler = joblib.load("models/scaler.pkl")

st.header("Enter Customer Details")

# Inputs
customerID = st.text_input("Customer ID", "0001")

gender = st.selectbox("Gender", ["Male", "Female"])
senior = st.selectbox("Senior Citizen", [0, 1])
partner = st.selectbox("Partner", ["Yes", "No"])
dependents = st.selectbox("Dependents", ["Yes", "No"])
phone = st.selectbox("Phone Service", ["Yes", "No"])
internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
tenure = st.number_input("Tenure (Months)", 0, 72, 12)
monthly = st.number_input("Monthly Charges", 0, 200, 50)
total = st.number_input("Total Charges", 0, 10000, 500)

# Convert values
gender = 1 if gender == "Male" else 0
partner = 1 if partner == "Yes" else 0
dependents = 1 if dependents == "Yes" else 0
phone = 1 if phone == "Yes" else 0
internet = 0 if internet == "No" else 1

# IMPORTANT: include customerID column
input_data = pd.DataFrame({
    "customerID": [customerID],
    "gender": [gender],
    "SeniorCitizen": [senior],
    "Partner": [partner],
    "Dependents": [dependents],
    "tenure": [tenure],
    "PhoneService": [phone],
    "InternetService": [internet],
    "MonthlyCharges": [monthly],
    "TotalCharges": [total]
})

# Scale
input_data = scaler.transform(input_data)

# Predict
if st.button("Predict Churn"):
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("Customer is likely to CHURN")
    else:
        st.success("Customer is NOT likely to churn")