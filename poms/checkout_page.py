# -*- coding: utf-8 -*-
"""
结账相关页面（Sauce Demo 会分几步：填信息 → 预览 → 完成）。

这个类把「在这一步要点什么、填什么」包在一起，测试里只调用方法名即可。
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from bases.base_page import BasePage


class CheckoutPage(BasePage):
    """结账流程里会用到的页面（同一类里写多个步骤的方法，新手可以先这样用）。"""

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def enter_shipping_info_and_continue(self, first_name, last_name, postal_code):
        """
        填写姓名邮编，点继续。

        点完后会到下一步（订单概览），所以要等一下「完成订单」按钮能点，
        表示页面已经切过去了。
        """
        self.type_text(*self.FIRST_NAME, text=first_name)
        self.type_text(*self.LAST_NAME, text=last_name)
        self.type_text(*self.POSTAL_CODE, text=postal_code)
        self.click(*self.CONTINUE_BUTTON)

        self.wait.until(EC.element_to_be_clickable(self.FINISH_BUTTON))

    def finish_order(self):
        """在最后一页点 Finish，并等到出现「感谢下单」那一类提示。"""
        self.click(*self.FINISH_BUTTON)
        self.wait.until(EC.visibility_of_element_located(self.COMPLETE_HEADER))

    def get_order_success_text(self):
        """读出完成页上的大标题文字，给测试里的 assert 用。"""
        return self.get_text_if_exists(*self.COMPLETE_HEADER, default="").strip()
