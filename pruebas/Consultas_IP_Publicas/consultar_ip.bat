@echo off
title Consultar Geolocalización de IP
setlocal

:inicio
cls
echo ===========================================
echo   CONSULTA DE IP PUBLICA
echo ===========================================
echo.

:: Verificar si 'requests' está instalado, si no, instalarlo
python -c "import requests" 2>nul
if %errorlevel% neq 0 (
    echo Instalando dependencia 'requests'...
    python -m pip install requests
    if %errorlevel% neq 0 (
        echo.
        echo [ERROR] No se pudo instalar 'requests'. 
        echo Verificá tu conexión a internet o proxy.
        pause
        exit /b
    )
)

set /p ip_address="Ingrese la direccion IP a consultar: "

if "%ip_address%"=="" goto inicio

python check_ip.py %ip_address%

echo.
echo Presione una tecla para realizar otra consulta o cierre la ventana...
pause > nul
goto inicio