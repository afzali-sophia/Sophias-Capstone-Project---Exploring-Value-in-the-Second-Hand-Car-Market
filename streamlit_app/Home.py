import streamlit as st

# Page config
st.set_page_config(
    page_title="Vehicle Insights Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for consistent nude theme
st.markdown(
    """
    <style>
        body {
            background-color: #fdf7f2;
        }
        .main {
            background-color: #fffaf5;
        }
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }
        h1 {
            color: #5b4b3a;
        }
        .stButton>button {
            background-color: #e0cfc2;
            color: #3a2e2b;
            border-radius: 10px;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# App title
st.title("🚗 Vehicle Market Insights Dashboard")

# Introduction text
st.markdown("""
Welcome to your interactive vehicle data dashboard.  
Use the sidebar to explore different pages with charts and filters.

This tool was built to help analyse trends across car listings, including:
- How **mileage** affects **price**
- Differences in **price bands**
- Regional pricing trends
- And more

The dataset was cleaned and enriched through a full ETL pipeline.
""")
