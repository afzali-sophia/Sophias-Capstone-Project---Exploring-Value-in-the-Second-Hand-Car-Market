import pandas as pd
from src.transform.transform import transform_data
from src.extract.extract import extract_data


# Test 1: Make sure transform_data returns a DataFrame
def test_transform_returns_dataframe():
    """
    Ensure that transform_data() returns a pandas DataFrame.
    This confirms the function doesn't return None or the wrong type.
    """
    raw_df = extract_data()
    transformed_df = transform_data(raw_df)
    assert isinstance(
        transformed_df, pd.DataFrame
    ), "transform_data() should return a DataFrame"


# Test 2: Make sure transformed data is not empty
def test_transform_not_empty():
    """
    Ensure the transformed DataFrame is not empty.
    This checks that the transformation step didn’t result in loss of all data.
    """
    raw_df = extract_data()
    transformed_df = transform_data(raw_df)
    assert not transformed_df.empty, "Transformed DataFrame is empty"


# Test 3: Check key columns are present after transformation
def test_transform_expected_columns():
    """
    Confirm expected columns exist after transformation.
    Adjust the set below if your transform logic drops or renames columns.
    """
    raw_df = extract_data()
    transformed_df = transform_data(raw_df)
    expected_columns = {
        "id",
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
        "type",
        "paint_color",
        "state",
        "posting_date",
    }
    missing = expected_columns.difference(transformed_df.columns)
    assert (
        not missing
    ), f"Missing expected columns after transformation: {missing}"


# Test 4: Confirm no nulls in critical columns after cleaning
def test_transform_no_nulls_in_key_columns():
    """
    Ensure critical columns (like id, price, year) have no missing
    values after cleaning. Helps validate that nulls were correctly
    removed or handled.
    """
    raw_df = extract_data()
    transformed_df = transform_data(raw_df)
    key_columns = ["id", "price", "year"]
    for col in key_columns:
        msg = f"Null values found in column: {col}"
        assert transformed_df[col].notnull().all(), msg
# Assigning the message to msg keeps the assert line under 80 characters


# Test 5: Validate data types are as expected (e.g., 'id' is int)
def test_transform_data_types():
    """
    Validate that important columns are cast to correct types.
    This ensures reliable use in downstream analysis or loading stages.
    """
    raw_df = extract_data()
    transformed_df = transform_data(raw_df)
    assert pd.api.types.is_integer_dtype(
        transformed_df["id"]
    ), "Column 'id' is not integer"
    assert pd.api.types.is_integer_dtype(
        transformed_df["year"]
    ), "Column 'year' is not integer"
    assert pd.api.types.is_float_dtype(
        transformed_df["price"]
    ), "Column 'price' is not float or integer"
