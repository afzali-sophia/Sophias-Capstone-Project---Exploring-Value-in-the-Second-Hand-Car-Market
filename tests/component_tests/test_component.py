import pandas as pd
from src.load.load import load_data


# Test: load_data creates a CSV file

def test_load_data_creates_csv(tmp_path):
    df = pd.DataFrame({"model": ["Corolla", "Civic"], "price": [8000, 9000]})
    output_file = tmp_path / "test_file.csv"
    load_data(df, output_file)
    assert output_file.exists(), "CSV file was not created"


# Test: load_data writes correct columns

def test_load_data_writes_correct_columns(tmp_path):
    df = pd.DataFrame({"manufacturer": ["Ford", "Toyota"], "odometer": [120000, 50000]})
    output_file = tmp_path / "output.csv"
    load_data(df, output_file)
    result = pd.read_csv(output_file)
    assert list(result.columns) == ["manufacturer", "odometer"], "Incorrect columns in saved CSV"


# Test: load_data preserves row count

def test_load_data_preserves_row_count(tmp_path):
    df = pd.DataFrame({"year": [2010, 2015, 2018], "price": [7000, 10000, 13000]})
    output_file = tmp_path / "row_test.csv"
    load_data(df, output_file)
    result = pd.read_csv(output_file)
    assert len(result) == 3, "Row count mismatch after saving and loading"


# Test: load_data handles empty DataFrame

def test_load_data_handles_empty_dataframe(tmp_path):
    df = pd.DataFrame(columns=["a", "b", "c"])  # empty but with headers
    output_file = tmp_path / "empty.csv"
    load_data(df, output_file)
    assert not output_file.exists(), "File should not be created for empty DataFrame"


# Test: load_data saves values correctly

def test_load_data_saves_correct_values(tmp_path):
    df = pd.DataFrame({"model": ["Fiesta"], "price": [5500]})
    output_file = tmp_path / "check_values.csv"
    load_data(df, output_file)
    result = pd.read_csv(output_file)
    assert result.loc[0, "model"] == "Fiesta", "Model value incorrect"
    assert result.loc[0, "price"] == 5500, "Price value incorrect"
