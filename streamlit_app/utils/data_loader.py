# utils/data_loader.py
import pandas as pd
import streamlit as st


@st.cache_data
def load_data():
    """
    Loads the cleaned and final vehicle dataset from output CSV.
    Returns a pandas DataFrame.
    """
    df = pd.read_csv("data/output/vehicles_final_output.csv")
    return df
