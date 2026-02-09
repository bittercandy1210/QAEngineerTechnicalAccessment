from selenium.webdriver.common.by import By
from .base_page import BasePage

class ProductPage(BasePage):
    ADD_TO_CART_BTN = (By.LINK_TEXT, "Add to cart")
    CART_NAV_LINK = (By.ID, "cartur")

    def add_to_cart(self):
        self.click(self.ADD_TO_CART_BTN)
        self.handle_alert()  # 處理彈窗

    def go_to_cart(self):
        self.click(self.CART_NAV_LINK)
