from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class InventoryPage:
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    BURGER_MENU = (By.ID, "react-burger-menu-btn")
    SORT_FILTER = (By.CLASS_NAME, "product_sort_container")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def esta_cargado(self):
        self.wait.until(EC.url_contains("/inventory.html"))
        return "/inventory.html" in self.driver.current_url

    def obtener_productos(self):
        return self.wait.until(EC.presence_of_all_elements_located(self.INVENTORY_ITEMS))

    def obtener_nombres_productos(self):
        return [producto.find_element(*self.ITEM_NAME).text for producto in self.obtener_productos()]

    def menu_visible(self):
        return self.wait.until(EC.visibility_of_element_located(self.BURGER_MENU)).is_displayed()

    def filtro_visible(self):
        return self.wait.until(EC.visibility_of_element_located(self.SORT_FILTER)).is_displayed()

    def agregar_producto(self, nombre):
        for producto in self.obtener_productos():
            nombre_producto = producto.find_element(*self.ITEM_NAME).text
            if nombre_producto == nombre:
                producto.find_element(By.TAG_NAME, "button").click()
                return
        raise AssertionError(f"No se encontró el producto: {nombre}")

    def obtener_contador_carrito(self):
        return self.wait.until(EC.visibility_of_element_located(self.CART_BADGE)).text

    def ir_al_carrito(self):
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()
        self.wait.until(EC.url_contains("/cart.html"))
