import streamlit as st
import joblib
import pandas as pd
model = joblib.load("trustBank_model.jb")
st.title("CreditWise Loan System")
st.write("Enter the details balow to predict the Loan_Approved")
inputs=['Applicant_Income', 'Coapplicant_Income', 'Age', 'Dependents',
       'Credit_Score', 'Existing_Loans', 'DTI_Ratio', 'Savings',
       'Collateral_Value', 'Loan_Amount', 'Loan_Term', 'Education_Level','Employment_Status_Salaried',
       'Employment_Status_Self-employed', 'Employment_Status_Unemployed',
       'Marital_Status_Single', 'Loan_Purpose_Car', 'Loan_Purpose_Education',
       'Loan_Purpose_Home', 'Loan_Purpose_Personal', 'Property_Area_Semiurban',
       'Property_Area_Urban', 'Gender_Male', 'Employer_Category_Government',
       'Employer_Category_MNC', 'Employer_Category_Private',
       'Employer_Category_Unemployed']
binary_cols=['Employment_Status_Salaried',
       'Employment_Status_Self-employed', 'Employment_Status_Unemployed',
       'Marital_Status_Single', 'Loan_Purpose_Car', 'Loan_Purpose_Education',
       'Loan_Purpose_Home', 'Loan_Purpose_Personal', 'Property_Area_Semiurban',
       'Property_Area_Urban', 'Gender_Male', 'Employer_Category_Government',
       'Employer_Category_MNC', 'Employer_Category_Private',
       'Employer_Category_Unemployed']
input_data={}
for features in inputs:
    if features in binary_cols:
        val=st.selectbox(features,["No","Yes"])
        input_data[features]=1 if val=="Yes" else 0
    else:
        input_data[features]=st.number_input(features,value=0.0)
    
if st.button("Predict Loan_Approved"):
    input_df=pd.DataFrame([input_data],columns=inputs)
    predictions=model.predict(input_df)
    st.success(f"Loan_Approved : {'Yes' if predictions[0] == 1 else 'No'}")