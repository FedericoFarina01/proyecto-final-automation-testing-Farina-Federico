import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.reader import read_invalid_users, read_valid_users

USUARIOS_VALIDOS = read_valid_users()
USUARIOS_INVALIDOS = read_invalid_users()


@pytest.mark.parametrize(
    "usuario",
    USUARIOS_VALIDOS,
    ids=[usuario["usuario"] for usuario in USUARIOS_VALIDOS],
)
def test_login_exitoso(driver, usuario):
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login(usuario["usuario"], usuario["password"])

    assert InventoryPage(driver).esta_cargado()


@pytest.mark.parametrize(
    "usuario",
    USUARIOS_INVALIDOS,
    ids=[usuario["usuario"] for usuario in USUARIOS_INVALIDOS],
)
def test_login_fallido(driver, usuario):
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login(usuario["usuario"], usuario["password"])

    assert "Epic sadface" in login_page.obtener_mensaje_error()
