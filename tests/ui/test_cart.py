import pytest
from playwright.sync_api import expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.ui
def test_add_item_updates_cart_badge(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    expect(inventory_page.cart_badge).to_be_hidden()

    inventory_page.add_item_to_cart("sauce-labs-backpack")
    expect(inventory_page.cart_badge).to_have_text("1")


@pytest.mark.ui
def test_remove_item_updates_cart_badge(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_item_to_cart("sauce-labs-backpack")
    expect(inventory_page.cart_badge).to_have_text("1")

    inventory_page.remove_item_from_cart("sauce-labs-backpack")
    expect(inventory_page.cart_badge).to_be_hidden()
