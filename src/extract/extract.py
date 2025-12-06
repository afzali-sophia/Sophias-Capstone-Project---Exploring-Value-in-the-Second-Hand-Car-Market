import pandas as pd
import logging

# Create a logger for this file.
# record messages in a log file when the extraction runs
logger = logging.getLogger(__name__)


def extract_data(file_path="data/raw/vehicles_messy.csv") -> pd.DataFrame:
    # This function loads the messy CSV file and returns it as a
    # pandas DataFrame. file_path can be changed by tests, so it is a
    # parameter.

    logger.info("Starting data extraction process")

    try:
        # Read the CSV file into a DataFrame.
        # If the file doesn't exist or is unreadable,
        # pandas will raise an error.
        df = pd.read_csv(file_path)

        # Log how many rows and columns were loaded.
        logger.info(f"Data extraction completed successfully - {df.shape}")

        return df

    except FileNotFoundError as e:
        # runs if the file path is wrong or the file does not exist.
        logger.error(f"File not found: {file_path}")
        raise e

    except Exception as e:
        # This catches any other unexpected error
        logger.error(f"An error occurred while reading the CSV file: {e}")
        raise e
