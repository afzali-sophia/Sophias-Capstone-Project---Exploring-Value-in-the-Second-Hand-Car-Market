import sys
from src.extract.extract import extract_data
from src.transform.transform import transform_data
from src.load.load import load_data
from src.utils.logging_utils import setup_logger


def main():
    # Setup ETL pipeline logger
    logger = setup_logger("etl_pipeline", "etl_pipeline.log")

    try:
        logger.info("Starting ETL pipeline")

        # Extract phase
        logger.info("Extracting data")
        raw_data = extract_data()
        logger.info("Extraction complete")

        # Transform phase
        logger.info("Transforming data")
        transformed_data = transform_data(raw_data)
        logger.info("Transformation complete")

        # Load phase
        logger.info("Loading data")
        load_data(transformed_data)
        logger.info("Load complete")

        logger.info("ETL pipeline completed successfully")
        print(" ETL pipeline completed successfully!")

    except Exception as e:
        logger.error(f"ETL pipeline failed: {e}")
        print(" ETL pipeline failed. Check the logs.")
        sys.exit(1)


if __name__ == "__main__":
    main()
