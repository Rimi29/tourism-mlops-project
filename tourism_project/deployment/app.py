import os
import streamlit as st
import pandas as pd
import joblib

# Load the model committed by the pipeline (sits next to this file)
model_path = os.path.join(os.path.dirname(__file__), "best_tourism_model_v1.joblib")
model = joblib.load(model_path)

st.title("Visit With Us App")
st.write("""
This application predicts  predicts whether a customer will purchase
the newly introduced Wellness Tourism Package before contacting them.
""")

TypeofContact  = st.selectbox("TypeofContact", ["Self Enquiry", "Company Invited"])
Occupation = st.selectbox("Occupation", ["Salaried", "Self Employed", "Businessman"])
Gender = st.selectbox("Gender", ["Male", "Female"])
ProductPitched = st.selectbox("ProductPitched", ["Basic", "Standard", "Advance"])
MaritalStatus = st.selectbox("MaritalStatus", ["Single", "Married", "Divorced"])
Designation = st.selectbox("Designation", ["Executive", "Managerial", "Professional", "Other"])
Age = st.number_input("Age", min_value=0, max_value=100, value=30)
CityTier = st.selectbox("CityTier", [1, 2, 3])
DurationOfPitch = st.number_input("DurationOfPitch", min_value=0, max_value=100, value=60)
NumberOfPersonVisiting = st.number_input("NumberOfPersonVisiting", min_value=0, max_value=10, value=2)
NumberOfFollowups = st.number_input("NumberOfFollowups", min_value=0, max_value=10, value=2)
PreferredPropertyStar = st.selectbox("PreferredPropertyStar", [1, 2, 3, 4, 5])
NumberOfTrips = st.number_input("NumberOfTrips", min_value=0, max_value=10, value=2)
Passport = st.selectbox("Passport", ["Yes", "No"])
PitchSatisfactionScore = st.number_input("PitchSatisfactionScore", min_value=0, max_value=10, value=5)
OwnCar = st.selectbox("OwnCar", ["Yes", "No"])
NumberOfChildrenVisiting = st.number_input("NumberOfChildrenVisiting", min_value=0, max_value=10, value=0)
MonthlyIncome = st.number_input("MonthlyIncome", min_value=0, max_value=100000, value=5000)


input_data = pd.DataFrame([{
    "TypeofContact": TypeofContact,
    "Occupation": Occupation,
    "Gender": Gender,
    "ProductPitched": ProductPitched,
    "MaritalStatus": MaritalStatus,
    "Designation": Designation,
    "Age": Age,
    "CityTier":CityTier,
    "DurationOfPitch": DurationOfPitch,
    "NumberOfPersonVisiting": NumberOfPersonVisiting,
    "NumberOfFollowups": NumberOfFollowups,
    "PreferredPropertyStar": PreferredPropertyStar,
    "NumberOfTrips": NumberOfTrips,
    "Passport": Passport,
    "PitchSatisfactionScore": PitchSatisfactionScore,
    "OwnCar": OwnCar,
    "NumberOfChildrenVisiting": NumberOfChildrenVisiting,
    "MonthlyIncome": MonthlyIncome
}])

if st.button("Predict Failure"):
    prediction = model.predict(input_data)[0]
    result = "Tourism Package Not Purchased" if prediction == 1 else "Tourism Package Purchased"
    st.subheader("Prediction Result:")
    st.success(f"The model predicts: **{result}**")
