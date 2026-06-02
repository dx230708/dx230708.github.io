import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="function")
def driver(request):
    """Fixture que inicializa el navegador de manera independiente para cada test."""
    opciones = Options()
    opciones.add_argument("--start-maximized")
    # Ignora errores menores de certificados en entornos corporativos
    opciones.add_argument("--ignore-certificate-errors")
    
    driver = webdriver.Chrome(options=opciones)
    
    yield driver
    
    # Lógica de evidencia: Si el test falló, toma captura de pantalla automática
    if request.node.rep_call.failed:
        if not os.path.exists("reports"):
            os.makedirs("reports")
        nombre_screenshot = f"reports/FALLO_{request.node.name}.png"
        driver.save_screenshot(nombre_screenshot)
        print(f"\n[EVIDENCIA] Captura de pantalla guardada por fallo en: {nombre_screenshot}")
        
    driver.quit()

# Hook corregido para versiones modernas de Pytest (sin el guion bajo final)
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

# Hook de Pytest para registrar el estado del resultado en el request
#@pytest.hookimpl(tryfirst=True, hookwrapper=True)
#def pytest_runtest_make_report(item, call):
#    outcome = yield
#    rep = outcome.get_result()
#    setattr(item, f"rep_{rep.when}", rep)