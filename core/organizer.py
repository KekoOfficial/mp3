import shutil
from pathlib import Path
from typing import Optional
from config import OUTPUT_UNICO, OUTPUT_LISTAS, OUTPUT_CANALES
from core.utils import sanitize_filename
from core.logger import log_download, log_error

def organize_file(filepath: Path, category: str, parent_name: Optional[str] = None) -> Path:
    """
    Moves the given downloaded audio file to its structured destination directory.
    - Category 'video' goes to output/unico/
    - Category 'playlist' goes to output/listas/<parent_name>/
    - Category 'channel' goes to output/canales/<parent_name>/
    """
    if not filepath.exists():
        raise FileNotFoundError(f"Source file {filepath} does not exist.")

    # Determine destination folder
    if category == 'video':
        dest_dir = OUTPUT_UNICO
    elif category == 'playlist':
        safe_parent = sanitize_filename(parent_name or "Playlist Desconocida")
        dest_dir = OUTPUT_LISTAS / safe_parent
    elif category == 'channel':
        safe_parent = sanitize_filename(parent_name or "Canal Desconocido")
        dest_dir = OUTPUT_CANALES / safe_parent
    else:
        dest_dir = OUTPUT_UNICO  # Default fallback

    dest_dir.mkdir(parents=True, exist_ok=True)

    # Sanitize destination filename
    safe_name = sanitize_filename(filepath.stem)
    dest_filename = f"{safe_name}{filepath.suffix}"
    dest_path = dest_dir / dest_filename

    # Handle duplicates by appending index if file exists
    counter = 1
    while dest_path.exists():
        dest_filename = f"{safe_name}_{counter}{filepath.suffix}"
        dest_path = dest_dir / dest_filename
        counter += 1

    try:
        shutil.move(str(filepath), str(dest_path))
        log_download(f"Organized file: {filepath.name} -> {dest_path}")
        return dest_path
    except Exception as e:
        log_error(f"Failed to organize file {filepath} to {dest_path}", e)
        raise e
