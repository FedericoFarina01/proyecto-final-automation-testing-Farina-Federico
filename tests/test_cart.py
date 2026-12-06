import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.reader import read_productos_json, read_valid_users

PRODUCTOS = read_productos_json()
USUARIO = read_valid_users()[0]


@pytest.mark.parametrize(
    "producto",
    PRODUCTOS,
    ids=[producto["nombre"] for producto in PRODUCTOS],
)
def test_agregar_producto_al_carrito(driver, producto):
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login(USUARIO["usuario"], USUARIO["password"])

    inventory_page = InventoryPage(driver)
    inventory_page.agregar_producto(producto["nombre"])

    assert inventory_page.obtener_contador_carrito() == "1"


def test_carrito_muestra_producto(driver):
    producto = PRODUCTOS[0]

    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login(USUARIO["usuario"], USUARIO["password"])

    inventory_page = InventoryPage(driver)
    inventory_page.agregar_producto(producto["nombre"])
    inventory_page.ir_al_carrito()

    cart_page = CartPage(driver)
    assert cart_page.obtener_nombre_producto() == producto["nombre"]
    assert cart_page.obtener_precio_producto() == producto["precio"]
