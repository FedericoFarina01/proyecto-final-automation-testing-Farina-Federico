import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    """Inicia una sesión de Chrome headless y la cierra al terminar cada test."""
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--incognito")

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(10)

    yield browser

    browser.quit()
