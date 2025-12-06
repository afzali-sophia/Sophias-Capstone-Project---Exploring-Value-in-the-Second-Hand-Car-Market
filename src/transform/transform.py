import pandas as pd
from pathlib import Path
from difflib import get_close_matches
from src.utils.file_utils import save_dataframe_to_csv


PROCESSED_DIR = Path("data/processed")  # Path where cleaned data will be saved
OUTPUT_DIR = Path("data/output")         # Path where final data will be saved
CURRENT_YEAR = 2025                      # Used to calculate vehicle age

# Set of known clean manufacturer names
KNOWN_MANUFACTURERS = {
    "Acura",
    "Alfa Romeo",
    "Aston Martin",
    "Audi",
    "Bentley",
    "Bmw",
    "Buick",
    "Cadillac",
    "Chevrolet",
    "Chrysler",
    "Dodge",
    "Fiat",
    "Ford",
    "Genesis",
    "Gmc",
    "Harley-Davidson",
    "Honda",
    "Hyundai",
    "Infiniti",
    "Jaguar",
    "Jeep",
    "Kia",
    "Land Rover",
    "Lexus",
    "Lincoln",
    "Mazda",
    "Mercedes-Benz",
    "Mini",
    "Mitsubishi",
    "Nissan",
    "Porsche",
    "Ram",
    "Subaru",
    "Tesla",
    "Toyota",
    "Volkswagen",
    "Volvo",
}


# MINI FUNCTIONS


def extract_digits(value):
    # Keep only digits from a string (e.g., odometer or price fields)
    if pd.isna(value):
        return None
    return "".join(char for char in str(value) if char.isdigit()) or None


def clean_year_value(value):
    # Try to extract a valid 4-digit year from a string
    if pd.isna(value):
        return None
    try:
        digits = "".join(char for char in str(value) if char.isdigit())
        if len(digits) >= 4:
            year = int(digits[:4])
            if 1900 <= year <= 2026:
                return year
    except (ValueError, TypeError):
        pass
    return None


def expand_state(abbr):
    # Convert US state abbreviations to full names
    states = {
        "AL": "Alabama",
        "AK": "Alaska",
        "AZ": "Arizona",
        "AR": "Arkansas",
        "CA": "California",
        "CO": "Colorado",
        "CT": "Connecticut",
        "DE": "Delaware",
        "FL": "Florida",
        "GA": "Georgia",
        "HI": "Hawaii",
        "ID": "Idaho",
        "IL": "Illinois",
        "IN": "Indiana",
        "IA": "Iowa",
        "KS": "Kansas",
        "KY": "Kentucky",
        "LA": "Louisiana",
        "ME": "Maine",
        "MD": "Maryland",
        "MA": "Massachusetts",
        "MI": "Michigan",
        "MN": "Minnesota",
        "MS": "Mississippi",
        "MO": "Missouri",
        "MT": "Montana",
        "NE": "Nebraska",
        "NV": "Nevada",
        "NH": "New Hampshire",
        "NJ": "New Jersey",
        "NM": "New Mexico",
        "NY": "New York",
        "NC": "North Carolina",
        "ND": "North Dakota",
        "OH": "Ohio",
        "OK": "Oklahoma",
        "OR": "Oregon",
        "PA": "Pennsylvania",
        "RI": "Rhode Island",
        "SC": "South Carolina",
        "SD": "South Dakota",
        "TN": "Tennessee",
        "TX": "Texas",
        "UT": "Utah",
        "VT": "Vermont",
        "VA": "Virginia",
        "WA": "Washington",
        "WV": "West Virginia",
        "WI": "Wisconsin",
        "WY": "Wyoming",
    }
    if pd.isna(abbr):
        return None
    return states.get(str(abbr).upper(), abbr)
    # ^Return full name or original if not found


def clean_text(text):
    # Remove any unusual symbols and keep letters, digits, space, dash
    if pd.isna(text):
        return text
    allowed_chars = (
        "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 -"
    )
    return "".join(char for char in str(text) if char in allowed_chars).strip()


def correct_manufacturer(value):
    # Attempt to match manufacturer names to known brands
    if pd.isna(value):
        return None
    value = clean_text(value).title()
    matches = get_close_matches(value, KNOWN_MANUFACTURERS, n=1, cutoff=0.6)
    return matches[0] if matches else value


# CLEANING THE DATA

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    # Keep only wanted columns
    wanted_cols = [
        "id",
        "url",
        "region",
        "region_url",
        "price",
        "year",
        "manufacturer",
        "model",
        "condition",
        "cylinders",
        "fuel",
        "odometer",
        "title_status",
        "transmission",
        "VIN",
        "drive",
        "size",
        "type",
        "paint_color",
        "image_url",
        "description",
        "state",
        "lat",
        "long",
        "posting_date",
    ]
    df = df[[c for c in df.columns if c in wanted_cols]].copy()

    # Clean year and remove rows with missing or invalid years
    df["year"] = df["year"].apply(clean_year_value)
    df = df.dropna(subset=["year"])

    # Convert price and odometer to numeric values
    for col in ["price", "odometer"]:
        df[col] = df[col].apply(extract_digits)
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Drop unrealistic or missing prices/odometers
    df = df.dropna(subset=["price", "odometer"])
    df = df[df["price"].between(100, 200000)]
    df = df[df["odometer"].between(0, 500000)]

    # Clean and title-case key text columns
    for col in ["manufacturer", "model", "title_status", "description"]:
        if col in df.columns:
            df[col] = df[col].astype(str).apply(clean_text).str.title()

    # Fix manufacturer spelling
    df["manufacturer"] = df["manufacturer"].apply(correct_manufacturer)

    # Extract numeric cylinders from strings
    if "cylinders" in df.columns:
        df["cylinders"] = df["cylinders"].apply(
            lambda v: "".join(c for c in str(v) if c.isdigit())
        )
        df["cylinders"] = pd.to_numeric(df["cylinders"], errors="coerce")

    # Standardise fuel type (e.g., "Gas" becomes "Petrol")
    if "fuel" in df.columns:
        df["fuel"] = (
            df["fuel"]
            .astype(str)
            .str.strip()
            .str.title()
            .replace({"Gas": "Petrol"})
        )

    # Title-case other key columns
    for col in ["transmission", "drive"]:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.title()

    # Convert state abbreviations to full names
    if "state" in df.columns:
        df["state"] = df["state"].apply(expand_state)

    # Drop unused or duplicate data
    df = df.drop(
        columns=["url", "region_url", "lat", "long", "image_url"],
        errors="ignore"
    )
    df = df.drop_duplicates().reset_index(drop=True)

    # Convert columns to integer safely
    for col in ["id", "year", "cylinders"]:
        if col in df.columns:
            df[col] = (
                pd.to_numeric(df[col], errors="coerce")
                .fillna(0)
                .astype("int64")
            )

    return df


# ADDING COLUMNS FOR INSIGHTS


def add_insight_columns(df: pd.DataFrame) -> pd.DataFrame:
    # Calculate age of the car
    df["year"] = (
        pd.to_numeric(df["year"], errors="coerce")
        .fillna(0)
        .astype("int64")
    )
    df["vehicle_age"] = CURRENT_YEAR - df["year"]

    # Calculate price per mile
    df["price_per_mile"] = round(df["price"] / df["odometer"], 2)
    df["high_mileage"] = df["odometer"] > 150000

    # Create bands for price, age, and mileage
    df["price_band"] = pd.cut(
        df["price"],
        [0, 5000, 15000, 30000, float("inf")],
        labels=["Low", "Medium", "High", "Luxury"]
    )
    df["age_band"] = pd.cut(
        df["vehicle_age"],
        [-1, 4, 9, 19, float("inf")],
        labels=["0-5", "6-10", "11-20", "20+"]
    )
    df["odometer_band"] = pd.cut(
        df["odometer"],
        [-1, 50000, 100000, 150000, float("inf")],
        labels=["0-50k", "50-100k", "100-150k", "150k+"]
    )

    # Flag premium or budget brands
    premium = ["Bmw", "Mercedes-Benz", "Audi", "Lexus", "Porsche"]
    df["is_premium_brand"] = df["manufacturer"].apply(
        lambda x: any(
            pb.lower() in str(x).lower() for pb in premium
        )
    )
    df["is_budget_car"] = df["price"] < 5000

    # Calculate price per year of age
    def calc_price_per_year(row):
        if row["vehicle_age"] > 0:
            return round(row["price"] / row["vehicle_age"], 2)
        return None
    df["price_per_year_of_age"] = df.apply(calc_price_per_year, axis=1)

    return df


# SECTION 4 — MAIN WRAPPER FUNCTION
# ^wraps the two stages above (cleaning and adding insights)
# and runs them in a specific order

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    # Clean messy data
    df_clean = clean_data(df)
    save_dataframe_to_csv(df_clean, PROCESSED_DIR, "vehicles_cleaned.csv")

    # Add insight columns to cleaned data
    df_final = add_insight_columns(df_clean)
    save_dataframe_to_csv(df_final, OUTPUT_DIR, "vehicles_final_output.csv")

    return df_final
