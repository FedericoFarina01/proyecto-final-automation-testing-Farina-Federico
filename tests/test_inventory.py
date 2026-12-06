from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.reader import read_valid_users

USUARIO = read_valid_users()[0]


def test_inventario_carga_productos(driver):
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login(USUARIO["usuario"], USUARIO["password"])

    inventory_page = InventoryPage(driver)
    nombres = inventory_page.obtener_nombres_productos()

    assert len(nombres) > 0
    assert all(nombre.strip() for nombre in nombres)
    assert inventory_page.menu_visible()
    assert inventory_page.filtro_visible()
