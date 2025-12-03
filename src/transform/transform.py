import pandas as pd
from src.utils.file_utils import save_dataframe_to_csv

OUTPUT_DIR = "data/processed"
FILE_NAME = "vehicles_cleaned.csv"


# Convert state abbreviation to full name
def expand_state(abbr):
    state_abbrev_to_name = {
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
    return state_abbrev_to_name.get(str(abbr).upper(), abbr)


def is_valid_lat_long(val):
    try:
        return -90 <= float(val) <= 90 or -180 <= float(val) <= 180
    except:
        return False


def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean the vehicles dataset, removing fake/messy rows"""

    # 1) Drop rows with missing critical data
    df = df.dropna(
        subset=["price", "odometer", "year", "manufacturer", "model"]
    )

    # 2) Remove junk values: filter by price and odometer range
    df = df[(df["price"] > 500) & (df["price"] < 100000)]
    df = df[(df["odometer"] > 1000) & (df["odometer"] < 300000)]

    # 3) Remove rows with random/junky characters (e.g. long nonsense strings)
    for col in ["manufacturer", "model", "description"]:
        if col in df.columns:
            df = df[df[col].str.len() < 60]  # long strings = likely fake
            df = df[~df[col].str.contains(r"[{}[\]^|~]", na=False)]

    # 4) Fix types
    df["year"] = pd.to_numeric(df["year"], errors="coerce").astype("Int64")
    df["odometer"] = pd.to_numeric(df["odometer"], errors="coerce").astype(
        "Int64"
    )
    df["price"] = pd.to_numeric(df["price"], errors="coerce").astype("Int64")
    df["cylinders"] = (
        df["cylinders"].astype(str).str.extract(r"(\d+)").astype("Int64")
    )

    # 5) Clean strings
    str_cols = [
        "manufacturer",
        "model",
        "fuel",
        "title_status",
        "transmission",
        "type",
        "drive",
    ]
    for col in str_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.title()

    # 6) Replace Gas with Petrol
    df["fuel"] = df["fuel"].replace("Gas", "Petrol")

    # 7) Standardise transmission and drive
    df["transmission"] = df["transmission"].replace(
        {"Auto": "Automatic", "Manual ": "Manual", "MANUAL": "Manual"}
    )
    df["drive"] = df["drive"].replace(
        {
            "4wd": "Four Wheel Drive",
            "fwd": "Front Wheel Drive",
            "rwd": "Rear Wheel Drive",
        }
    )

    # 8) Truncate long descriptions
    if "description" in df.columns:
        df["description"] = (
            df["description"].astype(str).str.strip().str.title()
        )
        df["description"] = df["description"].apply(
            lambda x: x if len(x) < 500 else x[:500]
        )

    # 9) Expand states
    df["state"] = df["state"].apply(lambda x: expand_state(x))

    # 10) Drop junk columns: URLs, lat/long
    df.drop(
        columns=["url", "region_url", "lat", "long"],
        errors="ignore",
        inplace=True,
    )

    # 11) Drop NA again
    df = df.dropna()

    # 12) Drop duplicates
    df = df.drop_duplicates().reset_index(drop=True)

    # 13) Save
    save_dataframe_to_csv(df, OUTPUT_DIR, FILE_NAME)

    return df
