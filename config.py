import os
from pathlib import Path

# Base Paths
BASE_DIR = Path(__file__).resolve().parent
CACHE_DIR = BASE_DIR / "cache"
TEMP_DIR = CACHE_DIR / "temp"
COOKIES_DIR = CACHE_DIR / "cookies"
METADATA_DIR = CACHE_DIR / "metadata"

LOGS_DIR = BASE_DIR / "logs"
LOG_FILE_DOWNLOAD = LOGS_DIR / "download.log"
LOG_FILE_ERROR = LOGS_DIR / "errors.log"
LOG_FILE_HISTORY = LOGS_DIR / "history.log"

OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_UNICO = OUTPUT_DIR / "unico"
OUTPUT_LISTAS = OUTPUT_DIR / "listas"
OUTPUT_CANALES = OUTPUT_DIR / "canales"

ASSETS_DIR = BASE_DIR / "assets"

# Create directories if they do not exist
for path in [CACHE_DIR, TEMP_DIR, COOKIES_DIR, METADATA_DIR, LOGS_DIR, OUTPUT_DIR, OUTPUT_UNICO, OUTPUT_LISTAS, OUTPUT_CANALES, ASSETS_DIR]:
    path.mkdir(parents=True, exist_ok=True)

# Application Config
MAX_WORKERS = 30
DEFAULT_AUDIO_FORMAT = "mp3"
DEFAULT_AUDIO_QUALITY = "192"  # kbps
