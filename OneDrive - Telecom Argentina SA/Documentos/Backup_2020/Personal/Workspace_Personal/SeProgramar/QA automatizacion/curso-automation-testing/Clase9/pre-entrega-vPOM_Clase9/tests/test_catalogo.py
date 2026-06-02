import pytest
import json
import os
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(BASE_DIR, "datos", "datos_prueba.json")) as f:
    datos = json.load(f)

@pytest.mark.smoke
def test_verificacion_catalogo(driver):
    """Valida los componentes esenciales del catálogo."""
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    
    login.navegar_a_login(datos["url"])
    login.login_exitoso(datos["usuario_valido"], datos["password_valido"])
    
    # Validaciones usando la API del Page Object
    assert inventory.obtener_texto_titulo() == datos["titulo_esperado"], "El título no coincide."
    assert inventory.contar_productos_visibles() > 0, "No hay productos listados."
    assert inventory.verificar_elementos_interfaz(), "Los elementos core de la UI no están visibles."