import yt_dlp
from typing import Dict, Any, Tuple
from core.logger import log_error, log_download

def extract_info(url: str) -> Tuple[str, Dict[str, Any]]:
    """
    Extracts metadata from a given URL using yt-dlp.
    Determines if it is a single video, a playlist, or a channel.
    Returns:
        A tuple of (type_str, metadata_dict)
        type_str is one of: 'video', 'playlist', 'channel'
    """
    ydl_opts = {
        'extract_flat': 'in_playlist',  # don't download, extract only list of items if playlist
        'skip_download': True,
        'quiet': True,
        'no_warnings': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            if not info:
                raise ValueError("No metadata returned by yt-dlp.")

            # Check for playlist or channel structure
            # channel URLs in yt-dlp usually have a channel, channel_id, or are parsed as playlists/channels
            is_playlist = info.get('_type') == 'playlist' or 'entries' in info

            if is_playlist:
                # Distinguish playlist vs channel.
                # yt-dlp playlist info often has 'webpage_url' containing '/channel/' or '/c/' or '@' or 'webpage_url_basename'
                webpage_url = info.get('webpage_url', '')
                is_channel_url = '/channel/' in webpage_url or '/c/' in webpage_url or '/user/' in webpage_url or '@' in webpage_url

                # Check extractor name or other fields
                extractor = info.get('extractor_key', '').lower()
                if is_channel_url or 'channel' in extractor or 'youtube:tab' in info.get('extractor', '').lower():
                    category = 'channel'
                else:
                    category = 'playlist'
            else:
                category = 'video'

            return category, info

    except Exception as e:
        log_error(f"Error extracting metadata for URL: {url}", e)
        raise e
