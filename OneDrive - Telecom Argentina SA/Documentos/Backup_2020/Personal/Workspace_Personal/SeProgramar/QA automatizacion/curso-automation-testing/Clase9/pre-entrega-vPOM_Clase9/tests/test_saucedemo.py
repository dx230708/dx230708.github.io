import json
import os
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import asegurar_carpeta_reportes

# --- SOLUCIÓN DE RUTA DINÁMICA ---
# Calculamos la ruta absoluta de la raíz del proyecto sin importar dónde corra Pytest
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ruta_json = os.path.join(BASE_DIR, "datos", "datos_prueba.json")

# Cargamos el archivo usando la ruta segura calculada
with open(ruta_json) as f:
    datos = json.load(f)
# ----------------------------------

def test_01_automation_login(driver):
    """Caso de Prueba 1: Automatización de Login Exitoso."""
    asegurar_carpeta_reportes()
    wait = WebDriverWait(driver, 10)
    
    # Navegar al sitio
    driver.get(datos["url"])
    
    # Cargar credenciales usando los IDs estables identificados
    wait.until(EC.presence_of_element_located((By.ID, "user-name"))).send_keys(datos["usuario_valido"])
    driver.find_element(By.ID, "password").send_keys(datos["password_valido"])
    driver.find_element(By.ID, "login-button").click()
    
    # Validar redirección a la página de inventario
    wait.until(EC.url_contains("/inventory.html"))
    assert "/inventory.html" in driver.current_url, "El login no redirigió a la página de inventario."

def test_02_navegacion_catalogo(driver):
    """Caso de Prueba 2: Verificación de elementos del Catálogo."""
    wait = WebDriverWait(driver, 10)
    driver.get(datos["url"])
    
    # Login rápido inicial para situarse
    wait.until(EC.presence_of_element_located((By.ID, "user-name"))).send_keys(datos["usuario_valido"])
    driver.find_element(By.ID, "password").send_keys(datos["password_valido"])
    driver.find_element(By.ID, "login-button").click()
    
    # 1. Verificar título de la página
    titulo_web = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "div.header_secondary_container .title")))
    assert titulo_web.text == datos["titulo_esperado"], f"Título incorrecto: se esperaba {datos['titulo_esperado']}"
    
    # 2. Comprobar productos visibles (al menos uno)
    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(productos) > 0, "No se detectaron productos en la página de inventario."
    
    # 3. Validar elementos clave (Menú hamburguesa y Filtros)
    menu_presente = driver.find_element(By.ID, "react-burger-menu-btn").is_displayed()
    filtros_presentes = driver.find_element(By.CLASS_NAME, "product_sort_container").is_displayed()
    
    assert menu_presente, "El botón de menú no está visible en la interfaz."
    assert filtros_presentes, "El selector de filtros no está visible en la interfaz."

def test_03_interaccion_carrito(driver):
    """Caso de Prueba 3: Flujo de agregar ítem y persistencia en carrito."""
    wait = WebDriverWait(driver, 10)
    driver.get(datos["url"])
    
    # Login inicial
    wait.until(EC.presence_of_element_located((By.ID, "user-name"))).send_keys(datos["usuario_valido"])
    driver.find_element(By.ID, "password").send_keys(datos["password_valido"])
    driver.find_element(By.ID, "login-button").click()
    
    # 1. Añadir el primer producto al carrito
    botones_add = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "btn_inventory")))
    botones_add[0].click()
    
    # 2. Verificar que el contador del carrito se incremente a 1
    badge_carrito = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
    assert badge_carrito.text == "1", f"Contador erróneo: marcaba '{badge_carrito.text}' en lugar de '1'"
    
    # Guardar el nombre del producto seleccionado para validarlo más adelante
    primer_producto = driver.find_elements(By.CLASS_NAME, "inventory_item_name")[0]
    nombre_esperado = primer_producto.text
    
    # 3. Navegar al carrito de compras
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    wait.until(EC.url_contains("/cart.html"))
    
    # 4. Comprobar que el producto añadido aparezca listado
    items_carrito = driver.find_elements(By.CLASS_NAME, "cart_item")
    assert len(items_carrito) > 0, "El carrito se encuentra vacío."
    
    nombre_en_carrito = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert nombre_en_carrito == nombre_esperado, f"El producto en el carrito ({nombre_en_carrito}) no coincide con el agregado ({nombre_esperado})"