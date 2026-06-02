@echo off
echo ================================================
echo   Compilando iperf_analyzer a .exe...
echo ================================================
echo.

:: Verificar que Python este disponible
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no esta instalado o no esta en el PATH.
    pause
    exit /b 1
)

:: Instalar dependencias si faltan
echo Instalando dependencias necesarias...
pip install openpyxl pyinstaller --quiet

echo.
echo Compilando el ejecutable...
pyinstaller --onefile --noconsole --name "AnalizadorIperf" iperf_analyzer.py

if errorlevel 1 (
    echo.
    echo ERROR durante la compilacion.
    pause
    exit /b 1
)

echo.
echo ================================================
echo   Listo! El ejecutable esta en:
echo   dist\AnalizadorIperf.exe
echo ================================================
echo.
pause
