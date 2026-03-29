# -*- coding: utf-8 -*-
"""
购物车页：列出已加购的商品，可以去结账（Checkout）。
"""

from selenium.webdriver.common.by import By

from bases.base_page import BasePage


class CartPage(BasePage):
    """购物车这一页。"""

    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def wait_until_loaded(self):
        """等到页面上能看到购物车条目，并且结账按钮能点。"""
        self.wait_for_visible(*self.CART_ITEMS)
        self.wait_for_clickable(*self.CHECKOUT_BUTTON)

    def get_cart_items_count(self):
        """购物车里现在有几行商品。"""
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def go_to_checkout(self):
        """点 Checkout，进入填写收件信息的页，并返回 CheckoutPage。"""
        from poms.checkout_page import CheckoutPage

        self.click(*self.CHECKOUT_BUTTON)
        return CheckoutPage(self.driver)
