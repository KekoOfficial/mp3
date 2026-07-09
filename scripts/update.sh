#!/bin/bash
# update.sh - Actualizar proyecto desde Git

echo "=== Buscando actualizaciones ==="
git pull origin main
echo "Instalando posibles nuevas dependencias..."
pip install -r requirements.txt
echo "¡Actualización finalizada con éxito!"
