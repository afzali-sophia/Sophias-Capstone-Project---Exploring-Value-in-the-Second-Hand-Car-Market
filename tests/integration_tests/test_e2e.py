import pandas as pd
from pathlib import Path
from src.extract.extract import extract_data
from src.transform.transform import transform_data
from src.load.load import load_data


# Define paths to key files used in ETL

RAW_CSV = Path("data/raw/vehicles_messy.csv")
CLEANED_CSV = Path("data/processed/vehicles_cleaned.csv")
FINAL_OUTPUT_CSV = Path("data/output/vehicles_final_output.csv")


def test_end_to_end_pipeline():
    """
    Full ETL integration test using real messy dataset.
    This checks whether extract, transform, and load steps run correctly
    and result in the expected output files and data structure.
    """

    # EXTRACT STAGE

    assert RAW_CSV.exists(), "Raw vehicles_messy.csv file does not exist"

    raw_df = extract_data(RAW_CSV)
    assert isinstance(raw_df, pd.DataFrame), "Extract did not return a DataFrame"
    assert not raw_df.empty, "Raw DataFrame is empty"

    # TRANSFORM STAGE

    final_df = transform_data(raw_df)
    assert isinstance(final_df, pd.DataFrame), "Transform did not return a DataFrame"

    # Check that key insight columns exist after transform
    assert "vehicle_age" in final_df.columns
    assert "price_per_mile" in final_df.columns
    assert "is_budget_car" in final_df.columns

    # Ensure at least 10% of original rows remain after cleaning
    assert len(final_df) > 0.1 * len(raw_df), "Too many rows were removed during transform"

    # LOAD STAGE

    load_data(final_df)

    # VALIDATE FILE OUTPUTS
    assert CLEANED_CSV.exists(), "Processed cleaned CSV was not saved"
    assert FINAL_OUTPUT_CSV.exists(), "Final output CSV was not saved"

    df_cleaned = pd.read_csv(CLEANED_CSV)
    df_output = pd.read_csv(FINAL_OUTPUT_CSV)

    assert not df_cleaned.empty, "Cleaned CSV is empty"
    assert not df_output.empty, "Final output CSV is empty"

    assert df_output.shape[0] == final_df.shape[0], "Saved output row count does not match transformed data"


# Dummy test to avoid empty file warning
def test_dummy():
    assert True
