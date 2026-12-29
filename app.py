import streamlit as st
import pandas as pd

st.set_page_config(page_title="Manufacturing Dashboard")

st.title("Manufacturing Predictive Maintenance")

st.subheader("Machine Failure Analysis")

st.write("Welcome to our Data Analytics Project!")

name = st.text_input("Enter Machine Name")

if st.button("Submit"):
    st.success(f"Machine Name: {name}")