import sys
import time
from typing import Dict, Any

class ProgressIndicator:
    """Handles and outputs friendly command line progress display."""

    def __init__(self, title: str = ""):
        self.title = title
        self.start_time = time.time()

    def hook(self, d: Dict[str, Any]):
        """yt-dlp progress hook callback."""
        status = d.get('status')
        if status == 'downloading':
            total = d.get('total_bytes') or d.get('total_bytes_estimate') or 0
            downloaded = d.get('downloaded_bytes', 0)

            # Format filename/title
            filename = d.get('filename', 'Unknown File')
            # Stripping directories
            short_filename = filename.split('/')[-1]

            if total > 0:
                percent = downloaded / total * 100
                bar_length = 30
                filled_length = int(round(bar_length * downloaded / float(total)))
                bar = '█' * filled_length + '-' * (bar_length - filled_length)

                # Calculate speed and ETA
                speed_bytes = d.get('speed', 0) or 0
                speed_str = self._format_speed(speed_bytes)
                eta = d.get('eta', 0) or 0
                eta_str = f"{eta}s" if eta else "Unknown"

                # Output progress
                sys.stdout.write(
                    f"\r📥 [{bar}] {percent:.1f}% | {speed_str} | ETA {eta_str} | {short_filename[:30]}"
                )
                sys.stdout.flush()
            else:
                downloaded_str = self._format_size(downloaded)
                sys.stdout.write(f"\r📥 Descargando: {downloaded_str} completados... | {short_filename[:30]}")
                sys.stdout.flush()

        elif status == 'finished':
            sys.stdout.write("\n✅ Descarga de video completada. Procesando conversión...\n")
            sys.stdout.flush()

        elif status == 'error':
            sys.stdout.write("\n❌ Error en la descarga del video.\n")
            sys.stdout.flush()

    def _format_speed(self, speed_bytes: float) -> str:
        if speed_bytes < 1024:
            return f"{speed_bytes:.1f} B/s"
        elif speed_bytes < 1024 * 1024:
            return f"{speed_bytes / 1024:.1f} KB/s"
        else:
            return f"{speed_bytes / (1024 * 1024):.1f} MB/s"

    def _format_size(self, size_bytes: float) -> str:
        if size_bytes < 1024:
            return f"{size_bytes:.1f} B"
        elif size_bytes < 1024 * 1024:
            return f"{size_bytes / 1024:.1f} KB"
        else:
            return f"{size_bytes / (1024 * 1024):.1f} MB"
