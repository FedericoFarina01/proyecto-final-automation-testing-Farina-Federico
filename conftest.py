import base64
import pathlib
from datetime import datetime

import pytest
import pytest_html
from selenium import webdriver


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--incognito")

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(10)

    yield browser

    browser.quit()


@pytest.fixture
def base_url():
    return "https://reqres.in/api"


@pytest.fixture
def headers():
    return {"x-api-key": "pub_5bca5ffc8772df976fcf8970168a1ad219ad499c472afbba2f27085fa4b4ef7d"}


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        # Solo capturar screenshot si el test tiene driver
        if driver is not None:
            carpeta = pathlib.Path("reports/screenshots")
            carpeta.mkdir(parents=True, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            archivo = carpeta / f"{item.name}_{timestamp}.png"

            driver.save_screenshot(str(archivo))

            imagen = base64.b64encode(archivo.read_bytes()).decode("utf-8")
            report.extras = [
                pytest_html.extras.png(imagen, name="Screenshot")
            ]
