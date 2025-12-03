import pandas as pd
from src.utils.file_utils import save_dataframe_to_csv
from src.utils.logging_utils import setup_logger

logger = setup_logger("load_data", "load_data.log")


def load_data(df: pd.DataFrame) -> None:
    """
    Load the transformed data into the output folder as a CSV file.

    Args:
        df (pd.DataFrame): The cleaned and transformed data.
    """
    if df is None or df.empty:
        logger.warning("No data to load - DataFrame is empty or None")
        return

    output_dir = "data/output"
    output_file = "vehicles_final_output.csv"

    try:
        logger.info("Starting data load process...")
        save_dataframe_to_csv(df, output_dir, output_file)
        logger.info("Data successfully saved to CSV.")
    except Exception as e:
        logger.error(f"Failed to save data: {e}")
        raise e
