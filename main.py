import os
import sys
from pathlib import Path
from version import __version__
from config import MAX_WORKERS, DEFAULT_AUDIO_QUALITY
from core.utils import check_ffmpeg, check_termux, get_asset_content
from core.logger import log_download, log_error, log_to_history
from core.extractor import extract_info
from core.downloader import download_video
from core.workers import download_parallel

def show_header():
    """Prints the logo and welcome banner."""
    logo = get_asset_content("logo.txt", "=== MP3 Downloader ===")
    banner = get_asset_content("banner.txt", "Descarga de videos, listas y canales")
    print("\033[96m" + logo + "\033[0m")
    print("\033[93m" + banner + "\033[0m")
    print(f"Versión: {__version__} | Entorno Termux: {'Sí' if check_termux() else 'No'}\n")

def main():
    show_header()

    # Check FFmpeg
    if not check_ffmpeg():
        print("\033[91m⚠️ Error: FFmpeg no está instalado o no se encuentra en el PATH.\033[0m")
        print("Por favor, instale FFmpeg para poder convertir audios a MP3.")
        sys.exit(1)

    while True:
        print("\n\033[94m==================================================\033[0m")
        url = input("🔗 Pegue el enlace de YouTube o presione Enter para salir: ").strip()
        if not url:
            print("\n¡Gracias por usar MP3 Downloader! Saliendo...")
            break

        print("\n🔍 Analizando enlace, por favor espere...")
        try:
            category, info = extract_info(url)
            title = info.get('title', 'Video/Lista sin título')
            print(f"\033[92m✅ Enlace detectado con éxito.\033[0m")
            print(f"📌 Tipo: {category.upper()}")
            print(f"🎵 Título/Nombre: {title}\n")

            # Configure concurrent/quality choices
            quality = input(f"🎙️ Calidad de audio MP3 (por defecto {DEFAULT_AUDIO_QUALITY} kbps): ").strip()
            if not quality:
                quality = DEFAULT_AUDIO_QUALITY

            if category == 'video':
                print(f"⏳ Descargando: {title}...")
                success, final_path = download_video(url, category, quality=quality)
                if success:
                    print(f"\n\033[92m✅ Descarga finalizada: {final_path}\033[0m")
                    log_to_history(url, title, category, "COMPLETED")
                else:
                    print(f"\n\033[91m❌ Error al descargar o convertir el video.\033[0m")
                    log_to_history(url, title, category, "FAILED")

            elif category in ('playlist', 'channel'):
                entries = info.get('entries', [])
                # Filter out any None entries
                valid_entries = [entry for entry in entries if entry is not None]
                total_items = len(valid_entries)

                print(f"📦 Esta {category} contiene {total_items} videos.")
                if total_items == 0:
                    print("\033[91m⚠️ No se encontraron videos disponibles para descargar.\033[0m")
                    continue

                workers_input = input(f"🚀 Número de descargas simultáneas (1-{MAX_WORKERS}, por defecto 5): ").strip()
                try:
                    workers = int(workers_input) if workers_input else 5
                    if workers < 1 or workers > MAX_WORKERS:
                        workers = 5
                except ValueError:
                    workers = 5

                print(f"\n⏳ Iniciando descargas simultáneas ({workers} hilos)...")

                def on_progress(completed, total):
                    sys.stdout.write(f"\r📊 Progreso de la lista: {completed}/{total} completados...")
                    sys.stdout.flush()

                results = download_parallel(
                    items=valid_entries,
                    category=category,
                    parent_name=title,
                    max_workers=workers,
                    quality=quality,
                    on_progress=on_progress
                )

                successful_downloads = sum(1 for r in results if r)
                print(f"\n\n\033[92m✅ Finalizado. {successful_downloads}/{total_items} descargas completas.\033[0m")
                log_to_history(url, title, category, f"COMPLETED ({successful_downloads}/{total_items})")

        except Exception as e:
            print(f"\033[91m❌ Ocurrió un error inesperado al procesar el enlace:\033[0m {e}")
            log_error("Failed in main loop execution", e)

if __name__ == '__main__':
    main()
