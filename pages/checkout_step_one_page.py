from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CheckoutStepOnePage:
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def completar_formulario(self, nombre, apellido, codigo_postal):
        self.wait.until(EC.visibility_of_element_located(self.FIRST_NAME)).send_keys(nombre)
        self.wait.until(EC.visibility_of_element_located(self.LAST_NAME)).send_keys(apellido)
        self.wait.until(EC.visibility_of_element_located(self.POSTAL_CODE)).send_keys(codigo_postal)

    def continuar(self):
        self.wait.until(EC.element_to_be_clickable(self.CONTINUE_BUTTON)).click()
        self.wait.until(EC.url_contains("/checkout-step-two.html"))
