@echo off
chcp 65001 > nul
echo ============================================
echo  WA Sender Pro - Instalador de Dependencias
echo  Desarrollado por SourDev
echo ============================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Python no está instalado
    echo.
    echo Por favor instala Python 3.8 o superior desde:
    echo https://www.python.org/downloads/
    echo.
    echo IMPORTANTE: Durante la instalación marca la opción "Add Python to PATH"
    pause
    exit /b 1
)

echo ✅ Python detectado
python --version
echo.

echo 📦 Instalando dependencias...
echo.

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ❌ Error durante la instalación
    pause
    exit /b 1
)

echo.
echo ============================================
echo ✅ Instalación completada exitosamente
echo ============================================
echo.
echo Ahora puedes ejecutar el programa con:
echo    ejecutar.bat
echo.
echo O compilar a .exe con:
echo    compilar_exe.bat
echo.
pause
