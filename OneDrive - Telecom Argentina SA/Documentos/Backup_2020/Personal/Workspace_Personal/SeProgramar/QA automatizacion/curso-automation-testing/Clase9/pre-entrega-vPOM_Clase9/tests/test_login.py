import pytest
import json
import os
from pages.login_page import LoginPage

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(BASE_DIR, "datos", "datos_prueba.json")) as f:
    datos = json.load(f)

@pytest.mark.smoke
def test_login_exitoso(driver):
    """Verifica el inicio de sesión correcto usando POM."""
    login = LoginPage(driver)
    login.navegar_a_login(datos["url"])
    login.login_exitoso(datos["usuario_valido"], datos["password_valido"])
    
    assert "/inventory.html" in driver.current_url, "Fallo en la redirección al inventario."