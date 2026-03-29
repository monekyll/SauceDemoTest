# -*- coding: utf-8 -*-
"""
conftest.py 是 pytest 的「配置文件」之一，名字固定叫这个。

这里主要做两件事：

1）把项目根目录加到 sys.path
   - 这样测试里才能写 from poms.xxx import ...
   - 否则 Python 可能找不到 bases、poms 这些文件夹。

2）定义一个叫 driver 的 fixture（夹具）
   - 测试函数如果参数里写了 driver，pytest 会自动：
     先执行下面 yield 前面的代码（打开浏览器）
     再跑你的测试
     最后执行 yield 后面的代码（关掉浏览器）
"""

import os
import pathlib
import sys

import pytest
from selenium import webdriver

# __file__ 是当前这个 conftest.py 的路径；parent 是 testcases；再 parent 是项目根目录
PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


@pytest.fixture
def driver():
    """
    给测试用例用的「浏览器」。

    用法：def test_xxx(driver):  # 参数名必须是 driver，和这里函数名一致
    """
    options = webdriver.ChromeOptions()
    # 调试时若希望测完浏览器不关，可在终端执行：export SELENIUM_DETACH=1 再 pytest
    if os.getenv("SELENIUM_DETACH", "0") == "1":
        options.add_experimental_option("detach", True)

    options.add_argument("--start-maximized")

    drv = webdriver.Chrome(options=options)
    # 避免整页加载卡太久（默认有时接近 300 秒）；太慢可调大：SELENIUM_PAGE_LOAD_TIMEOUT=120 pytest
    drv.set_page_load_timeout(int(os.getenv("SELENIUM_PAGE_LOAD_TIMEOUT", "90")))

    yield drv

    if os.getenv("SELENIUM_DETACH", "0") != "1":
        drv.quit()
