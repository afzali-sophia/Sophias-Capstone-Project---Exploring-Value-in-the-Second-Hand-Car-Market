import os
import pandas as pd


def save_dataframe_to_csv(
    df: pd.DataFrame, output_dir: str, filename: str
) -> None:
    """
    Save a pandas DataFrame to a CSV file.

    Args:
        df (pd.DataFrame): The DataFrame to save.
        output_dir (str): Directory where the CSV should be saved.
        filename (str): Name of the CSV file.
    """
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, filename)
    df.to_csv(output_path, index=False)
    print(f"Data saved to: {output_path}")
