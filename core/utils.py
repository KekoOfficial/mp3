import re
import sys
import shutil
import subprocess
from pathlib import Path
from config import ASSETS_DIR

def sanitize_filename(name: str) -> str:
    """Sanitizes filename strings to prevent system errors on Windows, Linux, and Termux."""
    if not name:
        return "unnamed"
    # Remove invalid characters
    name = re.sub(r'[\\/*?:"<>|]', "", name)
    # Strip spaces and dots
    name = name.strip().strip('.')
    return name if name else "unnamed"

def check_ffmpeg() -> bool:
    """Checks if ffmpeg is available in the system PATH."""
    return shutil.which("ffmpeg") is not None

def check_termux() -> bool:
    """Detects if the application is running inside a Termux terminal environment."""
    # Common Termux environment variables or path checks
    return "com.termux" in sys.executable or Path("/data/data/com.termux").exists()

def get_asset_content(filename: str, default: str = "") -> str:
    """Reads ASCII art assets or returns a default fallback."""
    asset_path = ASSETS_DIR / filename
    if asset_path.exists():
        try:
            return asset_path.read_text(encoding="utf-8")
        except Exception:
            return default
    return default
