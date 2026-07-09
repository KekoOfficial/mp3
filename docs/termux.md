# Guía para Termux (Android)

MP3 Downloader es completamente compatible con Termux en dispositivos Android. Sigue estos pasos para configurarlo correctamente.

## Instalación en Termux

1. Abre la aplicación de **Termux**.
2. Otorga permisos de almacenamiento para guardar tus descargas:
   ```bash
   termux-setup-storage
   ```
3. Instala Git si no lo tienes:
   ```bash
   pkg update && pkg install git -y
   ```
4. Clona el repositorio e ingresa a él:
   ```bash
   git clone https://github.com/NoaDev/mp3.git
   cd mp3
   ```
5. Dale permisos de ejecución al instalador y ejecútalo:
   ```bash
   chmod +x scripts/install.sh
   ./scripts/install.sh
   ```

El instalador se encargará de configurar Python, FFmpeg, yt-dlp y todo lo necesario en tu dispositivo.
