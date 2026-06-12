import logging
import os

if not os.path.exists("logs"):
    os.makedirs("logs")  # Fixed: proper indentation

logging.basicConfig(filename="logs/app.log", level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")  # Fixed: single line

logger = logging.getLogger("ecommerce")

def log_info(message):
    logger.info(message)  # Fixed: moved to new line

def log_warning(message):
    logger.warning(message)  # Fixed: moved to new line

def log_error(message):
    logger.error(message)  # Fixed: moved to new line

def log_exception(message):
    logger.exception(message)  # Fixed: moved to new line