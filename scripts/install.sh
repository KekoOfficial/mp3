#!/bin/bash
# install.sh - Instalación automática de dependencias

echo "=== Instalando Dependencias para MP3 Downloader ==="

# Detectar Termux
if [ -d "/data/data/com.termux" ]; then
    echo "Entorno Termux detectado. Instalando paquetes vía pkg..."
    pkg update && pkg upgrade -y
    pkg install python ffmpeg -y
else
    # Linux (Ubuntu/Debian)
    if [ -f /etc/debian_version ]; then
        echo "Entorno Debian/Ubuntu detectado. Instalando via apt..."
        sudo apt update
        sudo apt install -y python3 python3-pip ffmpeg
    else
        echo "Por favor asegúrese de tener Python3, Pip y FFmpeg instalados en su sistema."
    fi
fi

# Instalar dependencias de Python
echo "Instalando paquetes de Python..."
pip install -r requirements.txt

echo "¡Instalación completada!"
