import yt_dlp
import sys
from pathlib import Path
from typing import Optional, Dict, Any, Tuple
from config import TEMP_DIR, COOKIES_DIR
from core.progress import ProgressIndicator
from core.logger import log_download, log_error
from core.converter import convert_to_mp3
from core.organizer import organize_file
from core.utils import sanitize_filename

def download_video(
    url: str,
    category: str,
    parent_name: Optional[str] = None,
    quality: str = "192",
    progress_indicator: Optional[ProgressIndicator] = None
) -> Tuple[bool, Optional[Path]]:
    """
    Downloads a single video or track from a URL to the cache/temp folder,
    converts it to MP3, and moves/organizes it to the final output directory.

    Returns:
        A tuple: (success_boolean, final_filepath_or_none)
    """
    # Find any cookie file if stored in cache/cookies
    cookie_files = list(COOKIES_DIR.glob("*.txt"))
    cookie_path = str(cookie_files[0]) if cookie_files else None

    # Progress indicator
    if not progress_indicator:
        progress_indicator = ProgressIndicator()

    # We download in audio format best
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': str(TEMP_DIR / '%(title)s.%(ext)s'),
        'progress_hooks': [progress_indicator.hook],
        'quiet': True,
        'no_warnings': True,
        'ignoreerrors': True,  # Don't crash on single video failure in playlists
    }

    if cookie_path:
        ydl_opts['cookiefile'] = cookie_path

    try:
        log_download(f"Starting download for URL: {url} (Category: {category})")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Extract info to get filename and metadata
            info = ydl.extract_info(url, download=True)
            if not info:
                # Private or deleted video might return None or ignoreerrors leaves it
                log_error(f"Could not download or private/deleted video at URL: {url}")
                return False, None

            # If a playlist, it might return entries, but for download_video we want the actual single video details
            # If info is a list wrapper or similar
            if 'entries' in info:
                # yt-dlp extracted playlist here. We handle entries individually in workers.
                return False, None

            # Determine path of downloaded file
            # yt-dlp standardizes name, we can fetch it via prepare_filename
            downloaded_temp_path = Path(ydl.prepare_filename(info))

            # Since some extractors might write other extensions, let's find the actual downloaded file
            # or use downloaded_temp_path. With bestaudio, it could download as .webm, .m4a, etc.
            if not downloaded_temp_path.exists():
                # Try finding a file with the same stem in TEMP_DIR
                matching_files = list(TEMP_DIR.glob(f"{glob_escape(downloaded_temp_path.stem)}.*"))
                if matching_files:
                    downloaded_temp_path = matching_files[0]
                else:
                    log_error(f"Downloaded file not found at expected path: {downloaded_temp_path}")
                    return False, None

            log_download(f"Successfully downloaded to temp: {downloaded_temp_path}")

            # Convert to MP3
            log_download(f"Converting {downloaded_temp_path.name} to MP3...")
            mp3_path = convert_to_mp3(downloaded_temp_path, quality, info)

            # Organize
            log_download(f"Organizing converted file: {mp3_path.name}...")
            final_path = organize_file(mp3_path, category, parent_name)

            return True, final_path

    except Exception as e:
        log_error(f"Failed download_video for URL: {url}", e)
        return False, None

def glob_escape(name: str) -> str:
    """Escapes wildcards for pathlib glob."""
    return name.replace('[', '[[]').replace(']', '[]]')
