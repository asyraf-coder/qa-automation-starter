import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.ui
@pytest.mark.smoke
def test_complete_checkout_flow(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)

    # 1. Log in and add an item
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_item_to_cart("sauce-labs-backpack")
    inventory_page.open_cart()

    # 2. Proceed to checkout and fill customer details
    cart_page.proceed_to_checkout()
    checkout_page.fill_details("Jane", "Doe", "12345")

    # 3. Finish order and assert with auto-waiting expect()
    checkout_page.finish()
    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")


@pytest.mark.ui
def test_checkout_missing_first_name_shows_error(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_item_to_cart("sauce-labs-backpack")
    inventory_page.open_cart()

    cart_page.proceed_to_checkout()
    checkout_page.fill_details("", "Doe", "12345")

    expect(checkout_page.error_banner).to_contain_text("First Name is required")
