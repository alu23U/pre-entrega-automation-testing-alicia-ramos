from selenium.webdriver.common.by import By

def test_carrito(driver):
    driver.get("https://www.saucedemo.com")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    driver.find_element(By.CSS_SELECTOR, "button.btn_primary").click()
    texto_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
    assert texto_badge == "1"
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    nombre = driver.find_element(By.CLASS_NAME, "inventory_item_name")
    assert nombre.text == "Sauce Labs Backpack"
    print('Carrito ok', texto_badge)
