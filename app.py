import streamlit as st
import pandas as pd
import pickle
import json

# load model
model = pickle.load(open("salary_model.pkl", "rb"))

# load columns
with open("columns.json", "r") as f:
    columns = json.load(f)

st.title("💼 Salary Prediction")

# inputs
exp = st.number_input("Experience", 0, 30)
skills = st.number_input("Skills", 0, 50)
cert = st.number_input("Certifications", 0, 10)

job = st.text_input("Job Title (e.g. Data Scientist)")
location = st.text_input("Location (e.g. India)")
remote = st.text_input("Remote Work (Yes/No/Hybrid)")

if st.button("Predict"):

    input_df = pd.DataFrame(columns=columns)
    input_df.loc[0] = 0

    input_df["experience_years"] = exp
    input_df["skills_count"] = skills
    input_df["certifications"] = cert

    for col in columns:
        if job in col:
            input_df[col] = 1
        if location in col:
            input_df[col] = 1
        if remote in col:
            input_df[col] = 1

    pred = model.predict(input_df)

    st.success(f"💰 Salary: {pred[0]:,.2f}")