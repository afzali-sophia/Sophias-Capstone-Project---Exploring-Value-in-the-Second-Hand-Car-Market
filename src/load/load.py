import pandas as pd
from src.utils.logging_utils import setup_logger


# SETUP LOGGER

# Logs important messages like success, warnings, and errors to 'load_data.log'
logger = setup_logger("load_data", "load_data.log")


# LOAD FUNCTION


def load_data(df: pd.DataFrame, output_path: str = None) -> None:
    """
    Saves a DataFrame to a CSV file.

    Args:
        df (pd.DataFrame): The data you want to save.
        output_path (str, optional): Full file path to save to.
            If not given, it saves to 'data/output/vehicles_final_output.csv'.
    """

    # Check if there's any data to save
    if df is None or df.empty:
        logger.warning("No data to load — the DataFrame is empty or None.")
        return

    # Use default path if none is provided
    if output_path is None:
        output_path = "data/output/vehicles_final_output.csv"

    try:
        logger.info("Saving data to file...")
        df.to_csv(output_path, index=False)
        logger.info(f"Data saved successfully at {output_path}")
    except Exception as e:
        logger.error(f"Failed to save data: {e}")
        raise e
