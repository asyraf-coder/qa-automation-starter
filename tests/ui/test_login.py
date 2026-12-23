import re

import pytest
from playwright.sync_api import expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.ui
@pytest.mark.smoke
def test_valid_login(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url(re.compile(r".*inventory\.html"))
    expect(inventory_page.title).to_have_text("Products")


@pytest.mark.ui
@pytest.mark.parametrize(
    "username,password,expected_error",
    [
        ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out"),
        ("standard_user", "wrong_password", "Username and password do not match"),
        ("", "secret_sauce", "Username is required"),
    ],
)
def test_invalid_login_shows_error(page, username, password, expected_error):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login(username, password)

    expect(login_page.error_banner).to_contain_text(expected_error)
