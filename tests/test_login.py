import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger
from utils.reader import read_invalid_users, read_valid_users

USUARIOS_VALIDOS = read_valid_users()
USUARIOS_INVALIDOS = read_invalid_users()


@pytest.mark.parametrize(
    "usuario",
    USUARIOS_VALIDOS,
    ids=[usuario["usuario"] for usuario in USUARIOS_VALIDOS],
)
def test_login_exitoso(driver, usuario):
    logger.info("Iniciando prueba de login exitoso")
    login_page = LoginPage(driver)
    logger.info("Abriendo pagina de login")
    login_page.abrir()
    logger.info(f"Ingresando credenciales de {usuario['usuario']}")
    login_page.login(usuario["usuario"], usuario["password"])

    assert InventoryPage(driver).esta_cargado()
    logger.info("Login exitoso")


@pytest.mark.parametrize(
    "usuario",
    USUARIOS_INVALIDOS,
    ids=[usuario["usuario"] for usuario in USUARIOS_INVALIDOS],
)
def test_login_fallido(driver, usuario):
    logger.info("Iniciando prueba de login fallido")
    login_page = LoginPage(driver)
    logger.info("Abriendo pagina de login")
    login_page.abrir()
    logger.info(f"Ingresando credenciales invalidas de {usuario['usuario']}")
    login_page.login(usuario["usuario"], usuario["password"])

    assert "Epic sadface" in login_page.obtener_mensaje_error()
    logger.info("Mensaje de error validado correctamente")
