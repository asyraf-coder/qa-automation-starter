from playwright.sync_api import Page


class InventoryPage:
    """Page Object for the SauceDemo products page."""

    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator('[data-test="title"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')

    def is_loaded(self) -> bool:
        return "inventory.html" in self.page.url and self.title.inner_text() == "Products"

    def open_cart(self):
        self.cart_link.click()

    def add_item_to_cart(self, item_slug: str):
        """Example slug: 'sauce-labs-backpack'."""
        self.page.locator(f'[data-test="add-to-cart-{item_slug}"]').click()

    def remove_item_from_cart(self, item_slug: str):
        """Example slug: 'sauce-labs-backpack'."""
        self.page.locator(f'[data-test="remove-{item_slug}"]').click()

    def get_cart_count(self) -> int:
        if self.cart_badge.count() == 0:
            return 0
        return int(self.cart_badge.inner_text())
