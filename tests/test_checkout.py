from pages.cart_page import CartPage
from pages.checkout_complete_page import CheckoutCompletePage
from pages.checkout_step_one_page import CheckoutStepOnePage
from pages.checkout_step_two_page import CheckoutStepTwoPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.reader import read_productos_json, read_valid_users

PRODUCTO = read_productos_json()[0]
USUARIO = read_valid_users()[0]


def test_checkout_completo(driver):
    login_page = LoginPage(driver)
    login_page.abrir()
    login_page.login(USUARIO["usuario"], USUARIO["password"])

    inventory_page = InventoryPage(driver)
    inventory_page.agregar_producto(PRODUCTO["nombre"])
    inventory_page.ir_al_carrito()

    cart_page = CartPage(driver)
    cart_page.ir_al_checkout()

    checkout_step_one = CheckoutStepOnePage(driver)
    checkout_step_one.completar_formulario("Federico", "Farina", "1234")
    checkout_step_one.continuar()

    checkout_step_two = CheckoutStepTwoPage(driver)
    checkout_step_two.finalizar()

    checkout_complete = CheckoutCompletePage(driver)
    assert "Thank you for your order" in checkout_complete.obtener_mensaje_confirmacion()
