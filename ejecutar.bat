@echo off
chcp 65001 > nul
echo ============================================
echo  WA Sender Pro v1.0
echo  Desarrollado por SourDev
echo ============================================
echo.
echo Iniciando aplicación...
echo.

python wh.py

if errorlevel 1 (
    echo.
    echo ❌ Error al ejecutar el programa
    echo.
    echo Verifica que hayas instalado las dependencias:
    echo    instalar_dependencias.bat
    echo.
    pause
)
