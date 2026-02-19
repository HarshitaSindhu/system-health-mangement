# utils/logger.py

import logging
from config import LOG_PATH, DATE_FORMAT

logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt=DATE_FORMAT
)

logger = logging.getLogger("SystemHealthMonitor")

def log_info(message):
    logger.info(message)

def log_warning(message):
    logger.warning(message)

def log_error(message):
    logger.error(message)

def log_critical(message):
    logger.critical(message)
