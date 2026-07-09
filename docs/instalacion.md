# Instalación de MP3 Downloader

Este documento describe detalladamente los pasos para instalar la herramienta en distintas plataformas.

## Requisitos de Sistema
- **Python 3.13+** (mínimo Python 3.8+ recomendado)
- **FFmpeg** instalado y disponible en el PATH del sistema.

## Pasos de Instalación en Linux (Ubuntu/Debian)

1. **Clonar el repositorio o descargar el código**:
   ```bash
   git clone https://github.com/NoaDev/mp3.git
   cd mp3
   ```

2. **Ejecutar el script de instalación**:
   ```bash
   chmod +x scripts/install.sh
   ./scripts/install.sh
   ```

Este script instalará automáticamente las dependencias de sistema (como FFmpeg) y los paquetes requeridos por Python (indicados en `requirements.txt`).
