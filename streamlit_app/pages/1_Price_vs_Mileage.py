import pandas as pd
import altair as alt
import streamlit as st

# Load a small sample to avoid memory errors
df = pd.read_csv("data/output/vehicles_final_output.csv").sample(frac=0.05, random_state=1)

# Page title
st.title("Price vs Mileage")

# --- Filter section ---
col1, col2 = st.columns(2)

# Region filter
regions = sorted(df["region"].dropna().unique())
with col1:
    selected_regions = st.multiselect("Select Region(s):", regions, default=regions)

# Manufacturer filter
manufacturers = sorted(df["manufacturer"].dropna().unique())
with col2:
    selected_manufacturers = st.multiselect("Select Manufacturer(s):", manufacturers, default=manufacturers)

# Year range filter
min_year, max_year = int(df["year"].min()), int(df["year"].max())
year_range = st.slider("Select Year Range:", min_year, max_year, (min_year, max_year))

# Apply filters
filtered_df = df[
    (df["region"].isin(selected_regions)) &
    (df["manufacturer"].isin(selected_manufacturers)) &
    (df["year"] >= year_range[0]) &
    (df["year"] <= year_range[1])
]

# --- Chart: Price vs Odometer (Mileage) ---
scatter = alt.Chart(filtered_df).mark_circle(size=30, opacity=0.5).encode(
    x=alt.X("odometer", title="Mileage (in miles)"),
    y=alt.Y("price", title="Price (£)"),
    tooltip=["manufacturer", "model", "year", "price", "odometer"]
).properties(
    width=700,
    height=400,
    title="Relationship Between Vehicle Mileage and Price"
)

# Optional: trendline
trendline = scatter.transform_regression(
    "odometer", "price", method="linear"
).mark_line(color="red")

# Combine scatter + trendline
chart = scatter + trendline

# Show chart
st.altair_chart(chart, use_container_width=True)

# --- Summary ---
st.markdown(
    """
    This chart shows how **vehicle price typically decreases as mileage increases**.

    You can use the filters above to focus on specific regions, car brands, or year ranges.
    The red line shows the general trend based on your selections.

    **Insight**: Cars with lower mileage tend to maintain higher resale value. However, some manufacturers (e.g., luxury brands) may retain value better over time.
    """
)
