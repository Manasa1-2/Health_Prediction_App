import streamlit as st
from database import create_table, add_patient, view_patient, delete_patient, update_patient
from model import predict_health
from datetime import date
import pandas as pd
create_table()
st.title("Health Prediction Application")
st.write("Database Connected Successfully")

name = st.text_input("Full Name")
dob = st.date_input("Date of Birth")
email = st.text_input("Email Address")
glucose = st.number_input("Glucose", min_value=0.0)
haemoglobin = st.number_input("Haemoglobin", min_value=0.0)
cholesterol = st.number_input("Cholesterol", min_value=0.0)

if st.button("Add Patient"):
    if not name.strip():
        st.error("Name cannot be empty")
    elif "@" not in email:
        st.error("Enter a valid email")
    elif dob>date.today():
        st.error("Date of Birth cannot be a future date")
    else:
        remarks = predict_health(
            glucose, 
            haemoglobin,
            cholesterol
        )
        add_patient(
            name,
            str(dob),
            email,
            glucose,
            haemoglobin,
            cholesterol,
            remarks
        )
        st.success("Patient Added Successfully")
st.subheader("Patient Records")
if st.button("View Patients"):
    patients = view_patient()
    if patients:
        df = pd.DataFrame(
            patients,
            columns=["ID", "Name", "DOB", "Email", "Glucose", "Haemoglobin", "Cholesterol", "Remarks"]
        )
        st.dataframe(df)
    else:
        st.warning("No Records Found")
st.subheader("Update Patient")
update_id = st.number_input("Enter Patient ID to Update", min_value=1, step=1)
new_name = st.text_input("New Name")
new_dob = st.date_input("New DOB")
new_email = st.text_input("New Email")
new_glucose = st.number_input("New Glucose", min_value=0.0, key="g1")
new_haemoglobin = st.number_input("New Haemoglobin", min_value=0.0, key="h1")
new_cholesterol = st.number_input("New Cholesterol", min_value=0.0, key="c1")
if st.button("Update Patient"):
    new_remarks = predict_health(
        new_glucose,
        new_haemoglobin,
        new_cholesterol
    )
    update_patient(
        update_id, 
        new_name, 
        str(new_dob), 
        new_email,
        new_glucose, 
        new_haemoglobin, 
        new_cholesterol,
        new_remarks
    )
    st.success("Patient Updated Successfully")
st.subheader("Delete Patient")
delete_id = st.number_input("Enter Patient ID to delete", min_value=1, step=1, key="delete")
if st.button("Delete Patient"):
    delete_patient(delete_id)
    st.success("Patient Deleted Successfully")