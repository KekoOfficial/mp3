#!/bin/bash
# clean.sh - Limpiar caché y archivos temporales

echo "=== Limpiando archivos temporales y caché ==="
rm -rf cache/temp/*
rm -rf cache/metadata/*
echo "Limpieza completada."
