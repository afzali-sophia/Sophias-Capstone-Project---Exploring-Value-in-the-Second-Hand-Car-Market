import pandas as pd
from pathlib import Path
from src.load.load import load_data


# Helper function: Create dummy DataFrame
def make_dummy_df():
    """Return a small dummy DataFrame for testing."""
    return pd.DataFrame(
        {
            "id": [1, 2],
            "price": [5000, 15000],
            "manufacturer": ["Toyota", "Honda"],
        }
    )


# Test: Check if CSV file is created
def test_csv_file_is_created():
    """Test that load_data creates a CSV file in the correct folder."""
    df = make_dummy_df()
    output_path = Path("data/output/vehicles_final_output.csv")

    load_data(df)
    assert output_path.exists(), "Output CSV was not created"

    # Clean up test file
    output_path.unlink()


# Test: Check if saved file matches input
def test_saved_file_matches_dataframe():
    """Test that saved file contents match the original DataFrame."""
    df = make_dummy_df()
    output_path = Path("data/output/vehicles_final_output.csv")

    load_data(df)
    saved_df = pd.read_csv(output_path)

    pd.testing.assert_frame_equal(saved_df, df)

    output_path.unlink()


# Test: Check saved file format
def test_file_is_csv_format():
    """Test that the saved file has .csv extension."""
    df = make_dummy_df()
    output_path = Path("data/output/vehicles_final_output.csv")

    load_data(df)
    assert output_path.suffix == ".csv", "Saved file is not a .csv file"

    output_path.unlink()


# Test: Check saved file is not empty
def test_file_is_not_empty():
    """Test that the saved file is not empty."""
    df = make_dummy_df()
    output_path = Path("data/output/vehicles_final_output.csv")

    load_data(df)
    assert output_path.stat().st_size > 0, "Saved file is empty"

    output_path.unlink()


# Test: Check if file gets overwritten
def test_file_overwrites_existing():
    """Test that load_data can overwrite an existing file without error."""
    df1 = make_dummy_df()
    df2 = pd.DataFrame({"id": [3], "price": [9999], "manufacturer": ["Ford"]})
    output_path = Path("data/output/vehicles_final_output.csv")

    load_data(df1)
    assert output_path.exists()

    load_data(df2)
    saved_df = pd.read_csv(output_path)

    assert len(saved_df) == 1
    assert saved_df.iloc[0]["manufacturer"] == "Ford"

    output_path.unlink()
# It’s checking that when load_data() function is run twice on the same file,
# the second run replaces the file contents with the new data,
# instead of stacking or leaving the old stuff there