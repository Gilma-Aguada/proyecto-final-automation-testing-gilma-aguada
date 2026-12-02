from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


class InventoryPage:
    _TITLE = (By.CLASS_NAME, "title")
    _PRODUCTS = (By.CLASS_NAME, "inventory_item")
    _PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    _ADD_BUTTONS = (By.CSS_SELECTOR, "button[data-test*='add-to-cart']")
    _CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    _CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    _SORT_SELECT = (By.CLASS_NAME, "product_sort_container")
    _MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    _LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_titulo(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self._TITLE)).text

    def obtener_productos(self):
        return self.wait.until(EC.presence_of_all_elements_located(self._PRODUCTS))

    def obtener_nombres_productos(self) -> list[str]:
        elementos = self.wait.until(EC.presence_of_all_elements_located(self._PRODUCT_NAMES))
        return [el.text for el in elementos]

    def agregar_primer_producto(self):
        self.wait.until(EC.element_to_be_clickable(self._ADD_BUTTONS)).click()
        return self

    def agregar_producto_por_nombre(self, nombre_producto: str):
        items = self.wait.until(EC.presence_of_all_elements_located(self._PRODUCTS))
        for item in items:
            nombre = item.find_element(By.CLASS_NAME, "inventory_item_name").text
            if nombre == nombre_producto:
                boton = item.find_element(By.CSS_SELECTOR, "button[data-test*='add-to-cart']")
                self.wait.until(EC.element_to_be_clickable(boton)).click()
                return self
        raise ValueError(f"Producto no encontrado en el catalogo: {nombre_producto}")

    def obtener_contador_carrito(self) -> int:
        try:
            badge = self.driver.find_element(*self._CART_BADGE)
            return int(badge.text)
        except NoSuchElementException:
            return 0

    def ordenar_por(self, criterio: str):
        selector = self.wait.until(EC.presence_of_element_located(self._SORT_SELECT))
        Select(selector).select_by_value(criterio)
        return self

    def ir_al_carrito(self):
        self.wait.until(EC.element_to_be_clickable(self._CART_LINK)).click()
        from pages.cart_page import CartPage

        return CartPage(self.driver)

    def hacer_logout(self):
        self.wait.until(EC.element_to_be_clickable(self._MENU_BUTTON)).click()
        self.wait.until(EC.element_to_be_clickable(self._LOGOUT_LINK)).click()
        from pages.login_page import LoginPage

        return LoginPage(self.driver)