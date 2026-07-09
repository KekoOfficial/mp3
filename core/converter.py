import ffmpeg
import os
from pathlib import Path
from mutagen.easyid3 import EasyID3
from mutagen.id3 import ID3NoHeaderError
from core.logger import log_error, log_download

def convert_to_mp3(input_path: Path, output_quality: str = "192", metadata: dict = None) -> Path:
    """
    Converts a downloaded audio/video file to MP3 using ffmpeg.
    Also injects metadata tags (title, artist) if provided.
    """
    if not input_path.exists():
        raise FileNotFoundError(f"Input file for conversion does not exist: {input_path}")

    output_path = input_path.with_suffix(".mp3")

    # Run FFmpeg conversion
    try:
        # Overwrite existing if any temp left
        stream = ffmpeg.input(str(input_path))
        stream = ffmpeg.output(stream, str(output_path), acodec="libmp3lame", audio_bitrate=f"{output_quality}k", loglevel="error")
        ffmpeg.run(stream, overwrite_output=True)

        # Remove original source file
        if input_path.exists() and input_path != output_path:
            os.remove(input_path)

    except Exception as e:
        log_error(f"FFmpeg conversion failed for: {input_path}", e)
        # Attempt simple extension change fallback or pass through if already mp3?
        raise RuntimeError(f"FFmpeg conversion failed: {e}") from e

    # Inject metadata tags using Mutagen EasyID3
    if metadata and output_path.exists():
        try:
            try:
                audio = EasyID3(str(output_path))
            except ID3NoHeaderError:
                audio = EasyID3()
                audio.save(str(output_path))
                audio = EasyID3(str(output_path))

            title = metadata.get("title")
            artist = metadata.get("artist") or metadata.get("uploader")
            album = metadata.get("album") or metadata.get("playlist_title")

            if title:
                audio["title"] = str(title)
            if artist:
                audio["artist"] = str(artist)
            if album:
                audio["album"] = str(album)

            audio.save()
            log_download(f"Metadata tagged for {output_path.name}")
        except Exception as e:
            log_error(f"Failed to write ID3 tags to {output_path.name}", e)

    return output_path
