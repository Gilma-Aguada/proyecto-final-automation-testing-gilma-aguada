from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    URL = "https://www.saucedemo.com/"

    _USERNAME_INPUT = (By.ID, "user-name")
    _PASSWORD_INPUT = (By.ID, "password")
    _LOGIN_BUTTON = (By.ID, "login-button")
    _ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def abrir(self):
        self.driver.get(self.URL)
        return self

    def ingresar_usuario(self, usuario: str):
        campo = self.wait.until(EC.visibility_of_element_located(self._USERNAME_INPUT))
        campo.clear()
        campo.send_keys(usuario)
        return self

    def ingresar_password(self, password: str):
        campo = self.wait.until(EC.visibility_of_element_located(self._PASSWORD_INPUT))
        campo.clear()
        campo.send_keys(password)
        return self

    def hacer_login(self, usuario: str, password: str):
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.wait.until(EC.element_to_be_clickable(self._LOGIN_BUTTON)).click()
        from pages.inventory_page import InventoryPage

        return InventoryPage(self.driver)

    def obtener_mensaje_error(self) -> str:
        elemento = self.wait.until(EC.visibility_of_element_located(self._ERROR_MESSAGE))
        return elemento.text