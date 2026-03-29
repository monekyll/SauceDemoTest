# -*- coding: utf-8 -*-
"""
【用例文件怎么配合 POM？】

这一份是「测试用例」：描述业务步骤 + 断言（期望结果）。

页面细节（按钮 id、class）都在 poms 里；这里尽量只出现「人话」步骤。

阅读顺序建议：
1. 先看 poms/login_page.py、shop_list.py 里有哪些方法
2. 再回来看下面 test_，体会「测试很短、页面类很长」的分工
"""

from poms.login_page import LoginPage


def test_full_purchase_flow(driver):
    """
    一条完整场景：登录 → 在商品列表上加购/移除 → 进购物车 → 结账 → 看到成功提示。

    driver：pytest 从 conftest.py 里自动注入，不需要自己 new。
    """
    # 第 1 步：打开登录页（LoginPage 把 driver 包起来，后面都用「页面对象」操作）
    login_page = LoginPage(driver).open()

    # 第 2 步：登录；login 方法内部会返回 ShopListPage，表示「已经来到商品列表」
    shop_list = login_page.login("standard_user", "secret_sauce")

    # 第 3 步：显式等列表页加载完，再断言有商品
    shop_list.wait_until_loaded()
    assert shop_list.get_inventory_count() > 0, "产品页未找到商品"

    # 下面这一段：练习加购、角标变化（Sauce Demo 同一个按钮可以再加/再减）
    assert shop_list.get_inventory_count() >= 2, "商品数量不足，无法执行第 2 件商品操作"

    shop_list.add_product_by_index_and_wait(0, "1")
    assert shop_list.get_cart_badge_text() == "1"

    shop_list.add_product_by_index_and_wait(1, "2")
    assert shop_list.get_cart_badge_text() == "2"

    shop_list.add_product_by_index_and_wait(1, "1")
    assert shop_list.get_cart_badge_text() == "1"

    shop_list.add_product_by_index_and_wait(0, "0")
    assert shop_list.get_cart_badge_text() == "0"

    # 第 4 步：只留一件商品，去购物车
    shop_list.add_product_by_index_and_wait(0, "1")
    cart_page = shop_list.go_to_cart()
    cart_page.wait_until_loaded()

    assert cart_page.get_cart_items_count() == 1, "购物车内商品数量不正确"

    # 第 5 步：结账
    checkout_page = cart_page.go_to_checkout()
    checkout_page.enter_shipping_info_and_continue("Test", "User", "123456")
    checkout_page.finish_order()

    assert checkout_page.get_order_success_text() == "Thank you for your order!", "订单完成失败"
