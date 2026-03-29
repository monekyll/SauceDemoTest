# -*- coding: utf-8 -*-
"""
登录页 —— POM 的典型写法：

1. 上面用「类变量」把定位信息写在一起（找元素用的）。
2. 下面用「方法」描述在这个页面上能做什么（打开网页、登录）。

注意：USERNAME 这种写成 (By.ID, "user-name") 是一个二元组，
后面你会看到 self.click(*self.USERNAME) 里的星号，表示把元组拆开成两个参数传进去。
"""

from selenium.webdriver.common.by import By

from bases.base_page import BasePage


class LoginPage(BasePage):
    """对应 Sauce Demo 的登录界面。"""

    # 要打开的网址
    URL = "https://www.saucedemo.com/"

    # --- 页面上的元素怎么找（和浏览器 F12 里看到的一致）---
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    def open(self):
        """
        用浏览器打开登录页。

        最后 return self 是为了可以连着写：LoginPage(driver).open().login(...)
        新手也可以拆开两行写，效果一样。
        """
        self.driver.get(self.URL)
        return self

    def login(self, username, password):
        """
        输入账号密码并点登录。

        登录成功后会跳到「商品列表页」，所以这里返回一个 ShopListPage，
        这样测试里可以接着写：shop_list = login_page.login(...)

        import 写在函数里面：是为了防止 Python 两个文件互相 import 时出现「循环导入」。
        新手先记住：登录页需要「返回下一页的对象」，所以要在用到的时候再 import 那一页。
        """
        # *self.USERNAME 等价于 By.ID, "user-name" 两个参数传给 type_text
        self.type_text(*self.USERNAME, text=username)
        self.type_text(*self.PASSWORD, text=password)
        self.click(*self.LOGIN_BUTTON)

        from poms.shop_list import ShopListPage

        # 浏览器还是同一个 driver，只是我们用另一个页面对象类来包装它
        return ShopListPage(self.driver)
