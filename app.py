import streamlit as st
import numpy as np
import pickle

# Load the trained model
model = pickle.load(open('salary_model.pkl', 'rb'))

st.set_page_config(page_title="Salary Prediction App", page_icon="💵")

st.header("💵 Salary Prediction App")

years = st.number_input("Enter Years of Experience:", min_value=0.0, max_value=50.0, step=0.1, value=1.0)

button = st.button("Predict Salary")

if button:
    input_data = np.array([[years]])
    predicted_salary = model.predict(input_data)
    st.success(f"The predicted salary for {years} years of experience is: ₹{predicted_salary[0]:,.2f}")

