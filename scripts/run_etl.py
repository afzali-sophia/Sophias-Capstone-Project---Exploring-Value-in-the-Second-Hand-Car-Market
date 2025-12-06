import sys
from pathlib import Path

# Add the project root (folder containing "src") to Python path
ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))

import subprocess
from src.extract.extract import extract_data
from src.transform.transform import transform_data
from src.load.load import load_data
from src.utils.logging_utils import setup_logger

# Set up logging
logger = setup_logger("etl_pipeline", "etl_pipeline.log")


def run_etl():
    """Run the full ETL pipeline: extract, transform, load."""
    try:
        logger.info("Starting ETL pipeline")

        logger.info("Extracting data")
        raw_df = extract_data()
        logger.info("Extraction complete")

        logger.info("Transforming data")
        final_df = transform_data(raw_df)
        logger.info("Transformation complete")

        logger.info("Loading data")
        load_data(final_df)
        logger.info("Load complete")

        logger.info("ETL pipeline completed successfully")
        print("ETL pipeline completed successfully!")
        return True

    except Exception as e:
        logger.error(f"ETL pipeline failed: {e}")
        print("ETL pipeline failed. Check the logs.")
        return False


if __name__ == "__main__":
    # Run the ETL
    success = run_etl()

    # Launch Streamlit app if ETL succeeds
    if success:
        subprocess.run(["streamlit", "run", "streamlit_app/Home.py"])
