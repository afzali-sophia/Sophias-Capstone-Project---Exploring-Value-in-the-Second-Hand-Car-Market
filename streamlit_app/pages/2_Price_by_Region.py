import streamlit as st
import pandas as pd
import altair as alt
from pathlib import Path

# Load cleaned data
@st.cache_data
def load_data():
    data_path = Path("data/output/vehicles_final_output.csv")
    df = pd.read_csv(data_path)
    return df

df = load_data()

st.title("Price by Region")

# Optional filters
col1, col2 = st.columns(2)

selected_state = col1.selectbox("Select a state to filter by:", ["All"] + sorted(df["state"].dropna().unique().tolist()))
selected_condition = col2.selectbox("Select vehicle condition:", ["All"] + sorted(df["condition"].dropna().unique().tolist()))

# Filter dataset based on selections
filtered_df = df.copy()
if selected_state != "All":
    filtered_df = filtered_df[filtered_df["state"] == selected_state]
if selected_condition != "All":
    filtered_df = filtered_df[filtered_df["condition"] == selected_condition]

# Group by region and calculate average price
avg_price_by_region = filtered_df.groupby("region")["price"].mean().reset_index()
avg_price_by_region = avg_price_by_region.sort_values("price", ascending=False)

# Plot
bar_chart = (
    alt.Chart(avg_price_by_region.head(20))
    .mark_bar()
    .encode(
        x=alt.X("price", title="Average Price ($)"),
        y=alt.Y("region", sort="-x", title="Region"),
        tooltip=["region", "price"]
    )
    .properties(height=600)
)

st.altair_chart(bar_chart, use_container_width=True)

# Explanation block
st.markdown("""
### Why this matters

This chart shows how the average vehicle price varies across different regions.
You can filter by state or condition to see more specific trends. For example,
certain regions may consistently have more expensive listings — which could reflect local demand,
seller behaviour, or availability.

This is useful for understanding how location affects price, especially for buyers
or dealers looking across multiple areas.
""")