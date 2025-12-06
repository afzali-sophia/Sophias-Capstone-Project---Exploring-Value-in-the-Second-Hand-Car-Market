import logging
from pathlib import Path


# Ensure the 'logs' folder exists
def _ensure_log_directory(base_path: str = ".") -> Path:
    """
    Create a 'logs' folder inside the given base_path if it doesn't exist.
    Returns the full path to the logs directory.
    """
    log_dir = Path(base_path) / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    return log_dir


# Set up the log message format
def _create_formatter() -> logging.Formatter:
    """
    Defines how log messages will look: timestamp - logger name - level - message.
    Example: 2025-12-04 12:45:00,123 - etl_pipeline - INFO - Something happened
    """
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    return logging.Formatter(log_format)


# Create both file and console log handlers
def _create_handlers(log_dir: Path, file_path: str, level: int):
    """
    Creates both a file handler (writes logs to file) and a console handler (prints to screen).
    """
    file_handler = logging.FileHandler(file_path, encoding="utf-8")
    file_handler.setLevel(level)
    file_handler.setFormatter(_create_formatter())

    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    console_handler.setFormatter(_create_formatter())

    return file_handler, console_handler


# Main logger setup used across the project
def setup_logger(
    name: str,
    log_filename: str = "etl.log",
    level: int = logging.INFO,
    base_path: str = "."
) -> logging.Logger:
    """
    Create and return a logger with both file and console handlers.

    Args:
        name (str): Name of the logger (e.g. 'etl_pipeline').
        log_filename (str): File to write logs to.
        level (int): Logging level.
        base_path (str): Folder to create logs/ in.

    Returns:
        logging.Logger: Ready-to-use logger instance.
    """
    logger = logging.getLogger(name)

    # Remove existing handlers to avoid duplicates
    for handler in logger.handlers:
        logger.removeHandler(handler)
        handler.close()

    if not logger.handlers:
        log_dir = _ensure_log_directory(base_path)
        file_handler, console_handler = _create_handlers(
            log_dir, log_filename, level
        )

        logger.setLevel(level)
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger
