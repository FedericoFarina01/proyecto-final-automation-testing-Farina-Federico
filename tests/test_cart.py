import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger
from utils.reader import read_productos_json, read_valid_users

PRODUCTOS = read_productos_json()
USUARIO = read_valid_users()[0]


@pytest.mark.parametrize(
    "producto",
    PRODUCTOS,
    ids=[producto["nombre"] for producto in PRODUCTOS],
)
def test_agregar_producto_al_carrito(driver, producto):
    logger.info("Iniciando prueba de agregar producto al carrito")
    login_page = LoginPage(driver)
    logger.info("Abriendo pagina de login")
    login_page.abrir()
    logger.info(f"Iniciando sesion con {USUARIO['usuario']}")
    login_page.login(USUARIO["usuario"], USUARIO["password"])

    inventory_page = InventoryPage(driver)
    logger.info(f"Agregando producto: {producto['nombre']}")
    inventory_page.agregar_producto(producto["nombre"])

    contador = inventory_page.obtener_contador_carrito()
    logger.info(f"Contador del carrito: {contador}")
    assert contador == "1"


def test_carrito_muestra_producto(driver):
    logger.info("Iniciando prueba de carrito")
    producto = PRODUCTOS[0]

    login_page = LoginPage(driver)
    logger.info("Abriendo pagina de login")
    login_page.abrir()
    logger.info(f"Iniciando sesion con {USUARIO['usuario']}")
    login_page.login(USUARIO["usuario"], USUARIO["password"])

    inventory_page = InventoryPage(driver)
    logger.info(f"Agregando producto: {producto['nombre']}")
    inventory_page.agregar_producto(producto["nombre"])
    logger.info("Ingresando al carrito")
    inventory_page.ir_al_carrito()

    cart_page = CartPage(driver)
    nombre_carrito = cart_page.obtener_nombre_producto()
    precio_carrito = cart_page.obtener_precio_producto()
    logger.info(f"Producto en carrito: {nombre_carrito}")
    logger.info(f"Precio en carrito: {precio_carrito}")
    assert nombre_carrito == producto["nombre"]
    assert precio_carrito == producto["precio"]
    logger.info("Producto y precio validados correctamente")
