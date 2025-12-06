import os
import pandas as pd


# Purpose: Save a DataFrame as a CSV file in a chosen folder


def save_dataframe_to_csv(df: pd.DataFrame, output_dir: str, filename: str) -> None:
    """
    Save a pandas DataFrame to a CSV file.

    Args:
        df (pd.DataFrame): The DataFrame to save.
        output_dir (str): Directory where the CSV should be saved.
        filename (str): Name of the CSV file.
    """

    # Make sure the folder exists (create it if it doesn't)
    os.makedirs(output_dir, exist_ok=True)

    # Build the full file path
    output_path = os.path.join(output_dir, filename)

    # Save the DataFrame as a CSV file with no index column
    df.to_csv(output_path, index=False)

    # Print a confirmation message
    print(f"Data saved to: {output_path}")
