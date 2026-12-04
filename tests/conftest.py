import pytest
from selenium import webdriver

import pytest_html
import pathlib
import base64


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()

    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    
    options.add_argument("--incognito")
    driver = webdriver.Chrome(options=options)
        
    driver.implicitly_wait(10)
        
    yield driver
    
    driver.quit()
    
@pytest.fixture
def base_url():
    return "https://reqres.in/api"

@pytest.fixture
def headers():
    return {"x-api-key": "pro_a330f9d2d0ec852d2a97e3b8ac5db328e1998fd07dc013bce1581e790d161dc1"}
# captura de pantalla
@pytest.hookimpl(hookwrapper=True) 
def pytest_runtest_makereport (item, call):
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        
        carpeta = pathlib.Path("reports/screenshots")
        carpeta.mkdir(parents=True,exist_ok=True)
        archivo = carpeta /f" {item.name}.png"
        
        driver.save_screenshot(str(archivo))
        
        imagen = base64.b64encode(archivo.read_bytes()).decode("utf-8")
        report.extras = [
            pytest_html.extras.png(imagen,name="Screenshot")
        ]
        
