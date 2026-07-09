# MP3 Downloader 🎵

Herramienta potente y automatizada para descargar y convertir videos, listas de reproducción y canales enteros de YouTube en archivos MP3 con organización inteligente y metadatos ID3.

## 🚀 Características

* **Descargas Inteligentes:** Detecta si el enlace es un video individual, una lista de reproducción o un canal completo.
* **Organización Automática:** Guarda el contenido estructurado en carpetas:
  - `output/unico/`
  - `output/listas/Nombre Playlist/`
  - `output/canales/Nombre Canal/`
* **Velocidad Extrema:** Descargas simultáneas en paralelo utilizando hasta 30 hilos con `ThreadPoolExecutor`.
* **Conversión Óptima:** Conversión automática a formato MP3 de alta calidad (calidades configurables de 128, 192 o 320 kbps).
* **Metadatos Automáticos:** Agrega información ID3 (Título, Artista, Álbum) de forma automática al MP3 generado.
* **Robusto:** Reanudación de descargas, e ignora automáticamente videos privados o eliminados.
* **Compatible con Termux:** Totalmente preparado para funcionar en dispositivos móviles Android vía Termux.
* **Registro Completo:** Historial detallado de descargas, registro de errores y eventos en la carpeta `logs/`.

---

## 📁 Estructura del Proyecto

```
mp3/
│
├── main.py                  # Programa principal
├── requirements.txt         # Dependencias de Python
├── README.md                # Manual de uso
├── LICENSE                  # Licencia (opcional)
├── config.py                # Configuración general
├── version.py               # Información de versión
│
├── core/
│   ├── __init__.py
│   ├── downloader.py        # Descargas con yt-dlp
│   ├── extractor.py         # Detecta si es video, lista o canal
│   ├── organizer.py         # Organiza carpetas automáticamente
│   ├── converter.py         # Conversión a MP3 y etiquetado ID3
│   ├── progress.py          # Barra de progreso para terminal
│   ├── workers.py           # Descargas paralelas
│   ├── logger.py            # Registro de eventos
│   └── utils.py             # Funciones auxiliares
│
└── docs/
    ├── instalacion.md       # Guía de instalación
    ├── uso.md               # Guía detallada de uso
    └── termux.md            # Configuración para Termux
```

---

## 🛠️ Instalación rápida

### Requisitos previos
- Tener instalado [Python 3](https://www.python.org/)
- Tener instalado [FFmpeg](https://ffmpeg.org/)

### Pasos
```bash
# Clonar repositorio
git clone https://github.com/NoaDev/mp3.git
cd mp3

# Ejecutar script de instalación automática
chmod +x scripts/install.sh
./scripts/install.sh
```

---

## 🎮 Cómo usar

Inicia la herramienta ejecutando:
```bash
./scripts/start.sh
```
O manualmente:
```bash
python3 main.py
```
Pega el enlace de YouTube que deseas descargar, selecciona la calidad de audio e inicia el proceso.

Para más detalles, consulta la documentación en el directorio [docs/](docs/).
