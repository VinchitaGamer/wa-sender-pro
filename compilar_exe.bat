@echo off
chcp 65001 > nul
echo ============================================
echo  WA Sender Pro - Compilador a Ejecutable
echo  Desarrollado por SourDev
echo ============================================
echo.

REM Verificar PyInstaller
python -m pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo 📦 Instalando PyInstaller...
    python -m pip install pyinstaller
)

echo.
echo 🔧 Compilando a ejecutable (.exe)...
echo Esto puede tardar varios minutos...
echo.

REM Limpiar compilaciones anteriores
if exist build rmdir /s /q build
if exist dist\wh rmdir /s /q dist\wh

REM Compilar con PyInstaller
pyinstaller --noconfirm ^
    --onedir ^
    --windowed ^
    --name "WA_Sender_Pro" ^
    --icon=src/logo.png ^
    --add-data "src;src" ^
    --hidden-import=selenium ^
    --hidden-import=webdriver_manager ^
    --hidden-import=pandas ^
    --hidden-import=openpyxl ^
    --hidden-import=pyperclip ^
    --hidden-import=google.generativeai ^
    --collect-all selenium ^
    --collect-all webdriver_manager ^
    wh.py

if errorlevel 1 (
    echo.
    echo ❌ Error durante la compilación
    pause
    exit /b 1
)

echo.
echo ============================================
echo ✅ Compilación exitosa
echo ============================================
echo.
echo El ejecutable se encuentra en:
echo    dist\WA_Sender_Pro\
echo.
echo Archivo principal:
echo    dist\WA_Sender_Pro\WA_Sender_Pro.exe
echo.
echo IMPORTANTE: Debes copiar TODA la carpeta 'WA_Sender_Pro'
echo para distribuir el programa (no solo el .exe)
echo.
pause
