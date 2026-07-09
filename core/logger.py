import logging
from logging.handlers import RotatingFileHandler
from datetime import datetime
from config import LOG_FILE_DOWNLOAD, LOG_FILE_ERROR, LOG_FILE_HISTORY

# Ensure directory is ready
LOG_FILE_DOWNLOAD.parent.mkdir(parents=True, exist_ok=True)

# Formatter
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s', datefmt='%Y-%m-%d %H:%M:%S')

# Loggers
download_logger = logging.getLogger("downloader")
download_logger.setLevel(logging.INFO)
download_handler = RotatingFileHandler(LOG_FILE_DOWNLOAD, maxBytes=5*1024*1024, backupCount=3, encoding="utf-8")
download_handler.setFormatter(formatter)
download_logger.addHandler(download_handler)

error_logger = logging.getLogger("error_logger")
error_logger.setLevel(logging.ERROR)
error_handler = RotatingFileHandler(LOG_FILE_ERROR, maxBytes=5*1024*1024, backupCount=3, encoding="utf-8")
error_handler.setFormatter(formatter)
error_logger.addHandler(error_handler)

def log_download(message: str, level=logging.INFO):
    """Logs dynamic events regarding downlaods (progress, steps)."""
    download_logger.log(level, message)

def log_error(message: str, exception: Exception = None):
    """Logs runtime errors."""
    if exception:
        msg = f"{message} | Exception: {type(exception).__name__}: {exception}"
    else:
        msg = message
    error_logger.error(msg)

def log_to_history(url: str, title: str, category: str, status: str = "COMPLETED"):
    """Appends to a flat history log file for easy consumption."""
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    entry = f"{timestamp} | {category} | {status} | {title} | {url}\n"
    with open(LOG_FILE_HISTORY, "a", encoding="utf-8") as f:
        f.write(entry)
