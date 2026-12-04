from pages.login_page import LoginPage
import pytest
from utils.reader import read_users_csv
from utils.logger import logger

@pytest.mark.flaky(reruns=2,reruns_delay=5)

@pytest.mark.parametrize (
        "data",read_users_csv())
        
def test_login(driver, data):
    try:
        logger.info("Iniciando prueba de login")
        
        login_page: LoginPage = LoginPage(driver)
        
        
        driver.get("https://www.saucedemo.com/")
        logger.info("pagina abierta correctamente")
        
        login_page.login(data["usuario"],data["password"])
        logger.info("Ingreso de credenciales")
        
        if (data["tipo_usuario"]=="true"):
        
        #print ((data["tipo_usuario"]))     
            assert "/inventory.html" in driver.current_url
            logger.info("Login exitoso")
        
        elif data["tipo_usuario"]=="false":
            error = login_page.obtener_mensaje_error()
            print(error)
            
            assert"Epic sadfacehhh" in error
            logger.info("Prueba de maensaje de error valida")
    except Exception:
        logger.exception("Error durante la prueba de login")
        raise       
    
    