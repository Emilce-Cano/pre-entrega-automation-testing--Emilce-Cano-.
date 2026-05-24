from utils.helpers import login
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_login(driver):
    login(driver, "standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url 
    
    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"
    
def test_catalogo_productos(driver):
        
    login(driver, "standard_user", "secret_sauce")
    
    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"
    
    #valido productos
    products = driver.find_elements(By.CSS_SELECTOR, 
        "[data-test = 'inventory-item']")
        
    assert len(products) > 0
        
    nombre = products[0].find_element(By.CLASS_NAME, 
        "inventory_item_name").text
    assert nombre == "Sauce Labs Backpack"
        
    precio = products[0].find_element(By.CLASS_NAME, 
        "inventory_item_price").text
    assert precio != ""
        
def test_agregar_producto_al_carrito(driver):
    login(driver, "standard_user", "secret_sauce")
    
    wait = WebDriverWait(driver, 10)
    
    nombre_producto = driver.find_element(By.CLASS_NAME, 
        "inventory_item_name").text
    

    bnt_add = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[contains(text(), 'Add to cart')]"))
        )
    bnt_add.click()
    
    #validar contenido del carrito
    badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert badge.text == "1"
    
    
    #valida que se muestre el producto en el carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    producto_carrito = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert producto_carrito == nombre_producto

def test_interfaz(driver):
    login(driver, "standard_user", "secret_sauce")

    menu = driver.find_element(By.ID, "react-burger-menu-btn")
    assert menu.is_displayed()
    

    filtro = driver.find_element(By.CLASS_NAME, "product_sort_container")
    assert filtro.is_displayed()

    carrito = driver.find_element(By.CLASS_NAME, "shopping_cart_link")
    assert carrito.is_displayed()
    
    
def test_menu_funciona(driver):
    login(driver, "standard_user", "secret_sauce")

    wait = WebDriverWait(driver, 10)

    #botón menú
    menu_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "react-burger-menu-btn"))
    )
    menu_btn.click()

    #validar que se abrió el menú
    opcion_all = wait.until(
        EC.visibility_of_element_located((By.ID, "inventory_sidebar_link"))
    )

    opcion_logout = driver.find_element(By.ID, "logout_sidebar_link")

    assert opcion_all.is_displayed()
    assert opcion_logout.is_displayed()