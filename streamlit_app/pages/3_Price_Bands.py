import pandas as pd
import altair as alt
import streamlit as st

# Load a 5% random sample to avoid message size errors
df = pd.read_csv("data/output/vehicles_final_output.csv").sample(frac=0.05, random_state=1)

# Page title
st.title("Price Band Distribution")

# Shrink filter layout using columns
col1, col2 = st.columns(2)

# Region filter
regions = sorted(df["region"].dropna().unique())
with col1:
    selected_regions = st.multiselect("Region(s):", regions, default=regions)

# Manufacturer filter
manufacturers = sorted(df["manufacturer"].dropna().unique())
with col2:
    selected_manufacturers = st.multiselect("Manufacturer(s):", manufacturers, default=manufacturers)

# Apply filters
filtered_df = df[
    (df["region"].isin(selected_regions)) &
    (df["manufacturer"].isin(selected_manufacturers))
]

# Define custom order for price bands
price_band_order = ["Low", "Medium", "High", "Luxury"]
filtered_df["price_band"] = pd.Categorical(filtered_df["price_band"], categories=price_band_order, ordered=True)

# Create the bar chart
chart = alt.Chart(filtered_df).mark_bar().encode(
    x=alt.X("price_band", sort=price_band_order, title="Price Band"),
    y=alt.Y("count()", title="Number of Vehicles"),
    color=alt.Color("price_band", legend=None)
).properties(
    width=600,
    height=400,
    title="Number of Vehicles in Each Price Band"
)

# Show chart
st.altair_chart(chart, use_container_width=True)

# Summary paragraph
st.markdown(
    """
    This chart shows how many vehicles fall into each price band after applying your selected filters.

    - **Low:** Under £5,000  
    - **Medium:** £5,001-£15,000  
    - **High:** £15,001-£30,000  
    - **Luxury:** Over £30,000  

    Use the dropdowns above to explore how different regions and manufacturers affect the distribution.
    """
)
