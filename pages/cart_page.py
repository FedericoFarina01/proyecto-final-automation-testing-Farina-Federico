from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    ITEM_NAME = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    ITEM_PRICE = (By.CSS_SELECTOR, ".cart_item .inventory_item_price")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def _obtener_texto(self, locator):
        def leer_texto(driver):
            try:
                elemento = driver.find_element(*locator)
                return elemento.text if elemento.is_displayed() else False
            except StaleElementReferenceException:
                return False

        return self.wait.until(leer_texto)

    def obtener_nombre_producto(self):
        return self._obtener_texto(self.ITEM_NAME)

    def obtener_precio_producto(self):
        precio = self._obtener_texto(self.ITEM_PRICE)
        return float(precio.replace("$", ""))

    def ir_al_checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.CHECKOUT_BUTTON)).click()
        self.wait.until(EC.url_contains("/checkout-step-one.html"))
