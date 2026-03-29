# -*- coding: utf-8 -*-
"""
商品列表页（登录成功后看到的那一页，Sauce Demo 里标题是 Products）。

POM 思路：凡是「在这个页面上做的操作」，都写成这个类的方法，
例如：数有几个商品、点加购、看购物车角标、进购物车。
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from bases.base_page import BasePage


class ShopListPage(BasePage):
    """商品列表 / 商城首页这一屏。"""

    TITLE = (By.CLASS_NAME, "title")
    INVENTORY_ITEM = (By.CLASS_NAME, "inventory_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    INVENTORY_BUTTON = (By.CLASS_NAME, "btn_inventory")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def wait_until_loaded(self):
        """
        等到页面真的像「商品列表页」为止。

        Sauce Demo 里会有一个 class 叫 title 的区域，文字是 Products。
        """
        self.wait_for_visible(*self.TITLE)
        # 用官方封装好的条件，比手写 lambda 好读一点
        self.wait.until(EC.text_to_be_present_in_element(self.TITLE, "Products"))

    def get_inventory_count(self):
        """当前页上一共有多少个商品卡片。"""
        return len(self.driver.find_elements(*self.INVENTORY_ITEM))

    def get_product_name_by_index(self, index):
        """第 index 个商品的名字（从 0 开始数）。"""
        items = self.driver.find_elements(*self.INVENTORY_ITEM)
        one_item = items[index]
        return one_item.find_element(*self.ITEM_NAME).text.strip()

    def click_product_button_by_index(self, index):
        """
        点第 index 个商品旁边的按钮。

        Sauce Demo 里同一个按钮会在「加入购物车」和「移除」之间切换，
        所以这不是只叫「加购」，而是「点那一行的按钮」。

        每次操作前重新 find_elements：防止页面刷新后，旧的元素引用失效（俗称 stale element）。
        """
        items = self.driver.find_elements(*self.INVENTORY_ITEM)
        items[index].find_element(*self.INVENTORY_BUTTON).click()

    def get_cart_badge_text(self):
        """
        购物车图标上的数字。

        购物车是空的时候，角标可能不存在，这里统一当成 "0" 返回，方便断言。
        """
        text = self.get_text_if_exists(*self.CART_BADGE, default="").strip()
        if text:
            return text
        return "0"

    def wait_for_cart_badge(self, expected, timeout=10):
        """
        等到角标上的数字变成 expected。

        例如加购成功后，希望从 "0" 变成 "1"，就传 expected="1"。
        """
        wait = WebDriverWait(self.driver, timeout)
        wait.until(lambda d: self.get_cart_badge_text() == expected)

    def add_product_by_index_and_wait(self, index, expected_cart_count):
        """
        点一次商品按钮，并等待角标变成 expected_cart_count。

        测试用例里常用这种「动作 + 等待结果」的组合，读起来像步骤说明。
        """
        self.click_product_button_by_index(index)
        self.wait_for_cart_badge(expected_cart_count)

    def go_to_cart(self):
        """点购物车图标，进入购物车页，并返回 CartPage 方便继续写步骤。"""
        from poms.cart_page import CartPage

        self.click(*self.CART_LINK)
        return CartPage(self.driver)
