# -*- coding: utf-8 -*-
"""
【POM 里这一层是干什么的？】

Page Object Model（页面对象模式）一般会分三层理解：

1）测试用例（testcases 里的 test_xxx.py）
   - 只写「业务流程」：先登录、再加购、再断言……
   - 尽量不出现 By、find_element、WebDriverWait 等细节。

2）页面对象（poms 里的 LoginPage、ShopListPage……）
   - 每个类对应「一个网页」或「页面上的一块功能」。
   - 把「元素在哪、怎么点、怎么输入」写在这里。

3）基类 BasePage（就是本文件）
   - 多个页面都会用到的重复操作：等待元素出现、点击、输入……
   - 写一次，所有页面类继承后直接用，避免复制粘贴。

下面 BasePage 里的方法，就是给各个「页面对象」复用的工具方法。
"""

from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """
    所有页面对象的父类。

    用法：class LoginPage(BasePage): ...
    这样子类里可以直接写 self.driver、self.click(...) 等。
    """

    def __init__(self, driver, timeout=10):
        # driver：就是 Selenium 控制的浏览器，一般由 pytest 的 fixture 创建后传进来
        self.driver = driver
        # 最多等多少秒；找不到元素会报错，避免死等
        self.wait = WebDriverWait(driver, timeout)

    def wait_for_visible(self, by, value):
        """
        等待元素「能看见」再往下走。

        by：定位方式，例如 By.ID
        value：具体值，例如 "user-name"
        """
        return self.wait.until(EC.visibility_of_element_located((by, value)))

    def wait_for_clickable(self, by, value):
        """等待元素「能点击」（可见、且一般是可点的状态）。"""
        return self.wait.until(EC.element_to_be_clickable((by, value)))

    def type_text(self, by, value, text, clear=True):
        """
        在输入框里打字。

        这里用「能点击」再输入，比只判断「能看见」更稳一点。
        """
        element = self.wait_for_clickable(by, value)
        if clear:
            element.clear()
        element.send_keys(text)

    def click(self, by, value):
        """等到能点之后再 click，减少「点太快页面还没准备好」的失败。"""
        element = self.wait_for_clickable(by, value)
        element.click()

    def get_text_if_exists(self, by, value, default=""):
        """
        读元素上的文字。

        如果元素根本不存在（例如购物车角标为空时可能没有小红点），
        就返回 default，不要直接让程序崩掉，方便后面写断言。
        """
        try:
            return self.driver.find_element(by, value).text.strip()
        except NoSuchElementException:
            return default
