# Analizador iperf3 - Instrucciones

## ¿Qué hace?
Lee todos los archivos .txt generados por iperf3 en una carpeta,
extrae el bitrate de la línea [SUM] receiver, y genera un Excel
con una tabla y un gráfico de líneas (Atenuación vs Bitrate).

## Archivos incluidos
- `iperf_analyzer.py` → Script principal
- `compilar.bat`      → Genera el .exe (solo hacerlo una vez)

---

## PASO 1 — Compilar el .exe (solo la primera vez)

1. Copiá ambos archivos (`iperf_analyzer.py` y `compilar.bat`) a una carpeta.
2. Hacé doble click en `compilar.bat`.
3. Esperá a que termine (puede tardar 1-2 minutos).
4. El ejecutable quedará en la carpeta `dist\AnalizadorIperf.exe`.

> Requisito: tener Python instalado con pip disponible.

---

## PASO 2 — Usar el .exe

1. Copiá `AnalizadorIperf.exe` donde quieras (puede ir a cualquier carpeta).
2. Hacé doble click.
3. Aparece un mensaje de bienvenida → hacé click en OK.
4. Seleccioná la carpeta que contiene los archivos .txt.
5. El Excel `resultado_iperf.xlsx` se genera en esa misma carpeta.

---

## Formato esperado de los archivos

Los archivos deben seguir este patrón en el nombre:
    ...START-XX+YYAT.txt

Donde:
- XX = RSSI base (ej: 32)
- YY = Atenuación agregada (ej: 05)
- RSSI total = XX + YY (ej: 37 dB)

Ejemplo: `3890v3+Z4_E+2.4GHZ+START-32+05AT.txt`

Dentro de cada archivo se busca la última línea con:
    [SUM]  0.00-60.00 sec  ... Mbits/sec  receiver

---

## Errores frecuentes

| Error | Solución |
|-------|----------|
| "No se encontraron archivos .txt" | Verificá que la carpeta tenga archivos .txt |
| "No se pudieron extraer datos" | Verificá que los archivos tengan la línea [SUM] receiver |
| El .exe no abre | Ejecutalo como administrador |
