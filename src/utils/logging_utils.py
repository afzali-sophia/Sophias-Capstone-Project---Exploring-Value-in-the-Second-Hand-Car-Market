from pathlib import Path
import logging


# INTERNAL HELPER FUNCTIONS
# These are used inside setup_logger()


# Make sure a "logs" directory exists in the project root
def _ensure_log_directory(base_path=None):
    """Ensure the logs directory exists."""
    project_root = Path(base_path or __file__).resolve().parent.parent
    log_directory = project_root / 'logs'
    log_directory.mkdir(parents=True, exist_ok=True)
    return log_directory


# Define how log messages should be formatted
def _create_formatter():
    """Create a standard log formatter."""
    return logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
#           time - logger name - log level - message


# Create both file and console handlers for the logger
def _create_handlers(log_directory, log_file, level):
    """Create file and console handlers."""
    file_handler = logging.FileHandler(log_directory / log_file)
    file_handler.setLevel(level)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)

    formatter = _create_formatter()
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    return file_handler, console_handler


# MAIN FUNCTION: setup_logger()


# This function sets up logging for any script that wants it
# It writes logs to a file and also shows them in the terminal
def setup_logger(name, log_file, level=logging.DEBUG, base_path=None):
    """Function to setup a logger; can be used in multiple modules."""

    # Make sure the logs folder exists
    log_directory = _ensure_log_directory(base_path)

    # Create a logger with the given name
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Only add handlers if they don't already exist
    if not logger.handlers:
        file_handler, console_handler = _create_handlers(
            log_directory, log_file, level
        )
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger
