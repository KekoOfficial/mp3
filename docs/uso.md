# Guía de Uso de MP3 Downloader

Esta herramienta te permite descargar videos, listas de reproducción o canales de YouTube en formato de audio MP3 de forma automática y organizada.

## Iniciar el programa

Para ejecutar el programa, simplemente corre el siguiente script:
```bash
./scripts/start.sh
```
O de manera manual:
```bash
python3 main.py
```

## Flujo de Trabajo

1. **Copiar y pegar enlace**: Una vez iniciado el programa, se te solicitará un enlace de YouTube. Pega el enlace de un video individual, una playlist o un canal.
2. **Definir calidad**: Elige la calidad deseada en kbps (por ejemplo: `128`, `192` o `320`). Presiona enter para el valor por defecto (`192` kbps).
3. **Descargas simultáneas**: Si ingresaste un canal o lista de reproducción, podrás seleccionar cuántos videos descargar al mismo tiempo (hasta 30 hilos).
4. **Organización automática**: Al finalizar el proceso, los archivos se organizarán automáticamente en las siguientes carpetas:
   - `output/unico/`: Videos individuales.
   - `output/listas/Nombre de Playlist/`: Listas de reproducción organizadas por su título.
   - `output/canales/Nombre del Canal/`: Canales completos organizados por el nombre del canal.

## Historial y Limpieza

- Los registros e historial de descargas se encuentran en la carpeta `logs/`.
- Para borrar los archivos temporales de descarga, ejecuta:
  ```bash
  ./scripts/clean.sh
  ```
