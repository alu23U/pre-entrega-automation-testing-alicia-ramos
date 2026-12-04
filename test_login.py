from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pytest

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    yield driver
    driver.quit()

def test_login_exitoso(driver):
    # 1. Abrimos la pagina de Swag Labs
    driver.get("https://www.saucedemo.com")
    # 2. Escribimos usuario y contraseña
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    # 3. Click en login
    driver.find_element(By.ID, "login-button").click()
    # 4. Esperamos a que cargue el inventario
    WebDriverWait(driver, 10).until(EC.url_contains("/inventory.html"))
    # 5. Verificamos que entramos
    assert "/inventory.html" in driver.current_url
    print("Login OK")
