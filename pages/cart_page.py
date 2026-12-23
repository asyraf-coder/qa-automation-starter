from playwright.sync_api import Page


class CartPage:
    """Page Object for the SauceDemo shopping cart page."""

    def __init__(self, page: Page):
        self.page = page
        self.checkout_button = page.locator('[data-test="checkout"]')

    def proceed_to_checkout(self):
        self.checkout_button.click()
