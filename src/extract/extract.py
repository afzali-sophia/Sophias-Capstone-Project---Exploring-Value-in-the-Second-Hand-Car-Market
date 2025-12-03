import pandas as pd
import logging

logger = logging.getLogger(__name__)


def extract_data() -> pd.DataFrame:
    """
    Extracts raw vehicle data from CSV file and returns a DataFrame.
    """
    file_path = "data/raw/vehicles_messy.csv"
    logger.info("Starting data extraction process")

    try:
        df = pd.read_csv(file_path)
        logger.info(f"Data extraction completed successfully - {df.shape}")
        return df
    except FileNotFoundError as e:
        logger.error(f"File not found: {file_path}")
        raise e
    except Exception as e:
        logger.error(f"An error occurred while reading the CSV file: {e}")
        raise e
