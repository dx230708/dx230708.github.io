# Proyecto de Pre-Entrega Automation Testing - SauceDemo

## Propósito del Proyecto
Este proyecto tiene como finalidad automatizar los flujos básicos de navegación, control de accesos e interacciones de carrito en la plataforma de prácticas `SauceDemo.com` mediante scripts estables e independientes, aplicando metodologías de QA profesional aprendidas hasta la Clase 8.

## Tecnologías Utilizadas
- **Python 3.12**
- **Selenium WebDriver (v4.x+)** (con gestión automatizada de Drivers por Selenium Manager)
- **Pytest** como framework de ejecución de pruebas
- **Pytest-HTML** para la generación de reportes técnicos visuales

## Instrucciones de Instalación
1. Clonar este repositorio en tu espacio local.
2. Asegurarse de tener Python instalado ejecutando `python --version`.
3. Instalar las dependencias requeridas abriendo la terminal y ejecutando:
   ```bash
   pip install selenium pytest pytest-html
 
4. Ejecutar con: 
   python -m pytest -v --html=reports/reporte.html --self-contained-html

--------------------------------------------------------------------------------------
## Ejecución de Pruebas con Arquitectura POM
Para correr el conjunto de pruebas críticas ("Smoke Tests") bajo el Patrón de Diseño Page Object Model y generar el reporte específico de esta entrega, use:
```bash
python -m pytest -v -m smoke --html=reports/preentrega_pom.html --self-contained-html


## Paso final: Git Push y Pull Request (PR)
Una vez que el reporte dé todo verde en consola, subí la rama a GitHub:

```bash
git add .
git commit -m "refactor: Migración completa a patrón POM y tests individuales finalizados"
git push origin feature/pom-refactor