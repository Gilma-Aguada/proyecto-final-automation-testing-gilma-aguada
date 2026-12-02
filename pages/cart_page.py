from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_productos_en_carrito(self):
        for _ in range(3):
            try:
                elementos = self.wait.until(
                    EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item_name"))
                )
                return [el.text.strip() for el in elementos]
            except StaleElementReferenceException:
                continue
        elementos = self.driver.find_elements(By.CLASS_NAME, "inventory_item_name")
        return [el.text.strip() for el in elementos]