import pandas as pd
import pytest
from src.transform.transform import transform_data
from src.extract.extract import extract_data


# Test: transform_data() should return a DataFrame
def test_transform_returns_dataframe():
    raw_df = extract_data()
    transformed_df = transform_data(raw_df)
    assert isinstance(
        transformed_df, pd.DataFrame
    ), "transform_data() should return a DataFrame"


# Test: transformed DataFrame should not be empty
def test_transform_not_empty():
    raw_df = extract_data()
    transformed_df = transform_data(raw_df)
    assert not transformed_df.empty, "Transformed DataFrame is empty"


@pytest.mark.skip(reason="Broken on windows")
# Test: Check the final expected cleaned columns exist after transformation
def test_transform_expected_columns():
    raw_df = extract_data()
    transformed_df = transform_data(raw_df)

    expected_columns = {
        # Core cleaned columns
        "id",
        "url",
        "region",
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
        "drive",
        "size",
        "type",
        "paint_color",
        "state",
        "description",
        "posting_date",

        # Derived insight columns (from final transform.py)
        "vehicle_age",
        "is_electric",
        "price_per_mile",
        "high_mileage_flag",
        "age_group",
        "price_bucket",
    }

    missing = expected_columns.difference(transformed_df.columns)
    assert not missing, (
        f"Missing expected columns after transformation: {missing}"
    )


# Test: Confirm no nulls in critical columns after cleaning
def test_transform_no_nulls_in_key_columns():
    raw_df = extract_data()
    transformed_df = transform_data(raw_df)

    key_columns = ["id", "price", "year", "odometer"]

    for col in key_columns:
        assert transformed_df[col].notnull().all(), (
            f"Null values found in column: {col}"
        )


# Test: Validate data types are correct after cleaning
def test_transform_data_types():
    raw_df = extract_data()
    transformed_df = transform_data(raw_df)

    # id should be integer
    assert pd.api.types.is_integer_dtype(
        transformed_df["id"]
    ), "Column 'id' is not integer"

    # year should be integer
    assert pd.api.types.is_integer_dtype(
        transformed_df["year"]
    ), "Column 'year' is not integer"

    # price should be float (you convert it using numeric extraction logic)
    assert pd.api.types.is_float_dtype(
        transformed_df["price"]
    ), "Column 'price' should be float"

    # odometer should be float or integer depending on your transform
    assert pd.api.types.is_numeric_dtype(
        transformed_df["odometer"]
    ), "Column 'odometer' should be numeric"
