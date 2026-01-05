# Craigslist Used Car Listings – Exploring Value in the Second-Hand Market

This project analyses pricing trends in the used car market using a large public **Craigslist Cars & Trucks** dataset (~450,000 rows). It demonstrates a full **ETL pipeline** (extract, transform, load), automated testing, and an interactive **Streamlit dashboard** for exploratory analysis.

The aim is to understand how factors such as mileage, vehicle age, fuel type, and region influence car prices, while showcasing practical data engineering workflows on real-world, messy data.

---

## Project Motivation

As a car enthusiast who regularly browses AutoTrader and Craigslist listings, I wanted to explore how real market data behaves at scale. This dataset reflects genuine real-world issues — inconsistent formats, missing values, outliers, and free-text entries — making it ideal for demonstrating realistic data cleaning, transformation, and testing logic.

---

## Key Features

- End-to-end ETL pipeline built with Python
- Extensive data cleaning and standardisation logic
- Unit, component, and integration testing using pytest
- Multi-page Streamlit dashboard for interactive analysis
- Cross-platform compatibility (Windows and macOS)

---

## Tech Stack

- **Python**
- **pandas** – Core data manipulation
- **NumPy** – Derived metrics and calculations
- **Streamlit** – Interactive dashboard
- **Altair** – Lightweight visualisations
- **pytest** – Unit, component, and integration testing
- **pathlib / os** – Cross-platform file handling
- **logging** – Structured pipeline logging

---

## Project Structure

    src/                 # Extract, transform, load logic
    tests/               # Unit, component, and integration tests
    data/
    ├── raw/              # Original raw dataset
    ├── processed/        # Cleaned but minimally enriched data
    └── output/           # Final transformed dataset with insights
    streamlit_app/        # Streamlit pages and data loaders
    scripts/
    └── run_etl.py        # Runs ETL pipeline and launches dashboard

---

## How to Run the Project

1. **Clone the repository**
2. **Create and activate a virtual environment**
3. **Install dependencies**
   pip install -r requirements.txt
4. **Run the ETL pipeline**
   python scripts/run_etl.py
5. The **Streamlit dashboard** will launch automatically in your browser.

---

## ETL Pipeline Overview

### Extract

- Reads raw CSV using pandas
- Validates structure and logs dataset metadata
- Uses `@st.cache_data` for efficient reloading in Streamlit
- Ensures file-path consistency across platforms

### Transform

- Cleans and standardises 25+ messy columns
- Handles outliers, emojis, and inconsistent labels
- Applies fuzzy matching (TheFuzz) to manufacturer/model fields
- Adds derived insights like `price_per_mile`, `vehicle_age`, `is_budget_car`

### Load

- Saves outputs to two locations:
  - `data/processed/vehicles_cleaned.csv`
  - `data/output/vehicles_final_output.csv`

### Logging & Reliability

- Structured logging used to trace progress and debug issues
- Designed to work cross-platform (Windows/macOS)

---

## Testing Strategy

- **Unit tests** – Extract and transform logic
- **Component tests** – Output file checks
- **Integration tests** – Full pipeline run on real data

---

## Streamlit Dashboard

- **Price vs Mileage** – Scatter plot with filters
- **Price by Region** – State-level comparison
- **Price Bands** – Analyse budget/mid/high-value vehicles

---

## Key Insight

In many regions, used cars under £3,000 were not always high mileage – highlighting potential undervalued listings and challenging assumptions about cheap cars.

---

## Challenges Faced

- Cross-platform file issues (fixed with Path objects)
- Dashboard memory errors from large CSV (solved with filtering)
- Long test runtime (highlighted need for smaller test samples)
- Laptop failure 2 days before submission 

---

## Future Development

**Testing Improvements**
- Reduce test runtime with smaller datasets or parallel tests
- Split out smoke tests vs full regression tests

**Insight Enhancements**
- Model depreciation vs mileage curves
- Cluster cars by age, fuel type, and value retention
- Spot regional pricing outliers for specific brands

**Streamlit Improvements**
- Use session state to preserve filters
- Add tooltips and hover info
- Make filters adapt based on prior selections
