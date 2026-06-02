import pytest
import json
import os
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(BASE_DIR, "datos", "datos_prueba.json")) as f:
    datos = json.load(f)

@pytest.mark.smoke
def test_flujo_agregar_al_carrito(driver):
    """Comprueba la adición y persistencia de ítems en el carrito."""
    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    
    login.navegar_a_login(datos["url"])
    login.login_exitoso(datos["usuario_valido"], datos["password_valido"])
    
    nombre_esperado = inventory.obtainer_nombre_primer_producto() if hasattr(inventory, 'obtainer_nombre_primer_producto') else inventory.obtener_nombre_primer_producto()
    inventory.agregar_primer_producto_al_carrito()
    
    assert inventory.obtener_contador_carrito() == "1", "El badge del carrito no se incrementó."
    
    inventory.ir_al_carrito()
    assert "/cart.html" in driver.current_url, "No se navegó a la interfaz del carrito."
    
    nombre_en_carrito = driver.find_element(By.CLASS_NAME, "inventory_item_name").text if 'By' in globals() else inventory.driver.find_element("class name", "inventory_item_name").text
    assert nombre_en_carrito == nombre_esperado, "El ítem en el carrito es incorrecto."