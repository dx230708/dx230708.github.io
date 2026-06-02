@echo off
chcp 65001 >nul
title Analizador iperf3

:: Detectar comando Python disponible
set PYTHON_CMD=
python --version >nul 2>&1 && set PYTHON_CMD=python
if "%PYTHON_CMD%"=="" (
    python3 --version >nul 2>&1 && set PYTHON_CMD=python3
)
if "%PYTHON_CMD%"=="" (
    echo ERROR: No se encontro Python instalado.
    echo Instala Python desde https://www.python.org/downloads/
    echo Asegurate de marcar "Add Python to PATH" durante la instalacion.
    pause
    exit /b 1
)

:: Verificar e instalar openpyxl si no esta
%PYTHON_CMD% -c "import openpyxl" >nul 2>&1
if errorlevel 1 (
    echo Instalando dependencia openpyxl...
    %PYTHON_CMD% -m pip install openpyxl --quiet
)

:: Ejecutar el script principal (en la misma carpeta que este .bat)
%PYTHON_CMD% "%~dp0iperf_analyzer.py"
