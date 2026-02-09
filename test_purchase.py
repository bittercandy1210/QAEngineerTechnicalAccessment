import pytest
from selenium import webdriver
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage

@pytest.fixture
def driver():
    # Chrome Driver
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

def test_purchase_flow(driver):
    # 每一個頁面物件
    home = HomePage(driver)
    product = ProductPage(driver)
    cart = CartPage(driver)

    # 1. 瀏覽商品頁
    home.open()
    home.go_to_laptops_and_select_product()

    # 2. 加入購物車頁
    product.add_to_cart()
    product.go_to_cart()

    # 3. 結帳流程頁
    # 填寫 Name 與 Credit Card (其他選填)
    cart.place_order(name="Test User", credit_card="1234-5678-9012-3456")

    # 4. 驗證的部分
    assert "Thank you for your purchase!" == cart.get_success_message()

    # btw 輸出 Id 與 Amount 到 Console
    details = cart.get_order_details()
    print(f"Captured ID: {details['id']}")
    print(f"Captured Amount: {details['amount']}")

def test_purchase_negative_empty_fields(driver):
    """
    Part 2: 負向測試
    """
    # 初始化
    home = HomePage(driver)
    product = ProductPage(driver)
    cart = CartPage(driver)

    # 1. 前置作業：先加一個商品到購物車，才能進行結帳
    home.open()
    home.go_to_laptops_and_select_product()
    product.add_to_cart()
    product.go_to_cart()

    # 2. 執行負向操作
    print("\n--- 傳入空字串，模擬未填寫資料 ---")
    cart.place_order(name="", credit_card="")

    # 3. 驗證 Bug 是否重現 (Current Behavior)
    try:
        cart.handle_alert() # 成功!
        print("成功複製出bug了!")
    except:
        # 測試失敗跳出提示
        pytest.fail("預期的Alert沒顯示!")