from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CheckoutStepTwoPage:
    FINISH_BUTTON = (By.ID, "finish")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def finalizar(self):
        self.wait.until(EC.element_to_be_clickable(self.FINISH_BUTTON)).click()
        self.wait.until(EC.url_contains("/checkout-complete.html"))
