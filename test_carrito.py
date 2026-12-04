from selenium.webdriver.common.by import By

def test_carrito(driver):
    # 1 Login - driver ya viene de conftest.py
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # 2 Agregar la mochila al carrito
    driver.find_element(By.CSS_SELECTOR, "button.btn_primary").click()

    # 3 Verificar el numero en el badge del carrito
    texto_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
    assert texto_badge == "1"  # tiene que decir 1

    # 4 Ir al carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # 5 Verificar que el nombre del producto este en el carrito
    nombre = driver.find_element(By.CLASS_NAME, "inventory_item_name")
    assert nombre.text == "Sauce Labs Backpack"
    print('Carrito ok', texto_badge)
