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
    #tengo que validad que haya productos. es el largo de la lista
        assert len(products) > 0
    
        nombre = products[0].find_element(By.CLASS_NAME, 
        "inventory_item_name").text
        assert nombre == "Sauce Labs Backpack"
        
        precio = products[0].find_element(By.CLASS_NAME, 
                "inventory_item_price").text
        assert precio != ""