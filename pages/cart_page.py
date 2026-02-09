from selenium.webdriver.common.by import By
from .base_page import BasePage
import re

class CartPage(BasePage):
    PLACE_ORDER_BTN = (By.XPATH, "//button[text()='Place Order']")
    NAME_INPUT = (By.ID, "name")
    CARD_INPUT = (By.ID, "card")
    PURCHASE_BTN = (By.XPATH, "//button[text()='Purchase']")
    SUCCESS_MSG = (By.XPATH, "//h2[text()='Thank you for your purchase!']")
    CONFIRMATION_INFO = (By.CSS_SELECTOR, "p.lead.text-muted") # 包含 ID 和 Amount 的文字區塊
    OK_BTN = (By.XPATH, "//button[text()='OK']")

    def place_order(self, name, credit_card):
        self.click(self.PLACE_ORDER_BTN)
        self.input_text(self.NAME_INPUT, name)
        self.input_text(self.CARD_INPUT, credit_card)
        self.click(self.PURCHASE_BTN)

    def get_success_message(self):
        return self.get_text(self.SUCCESS_MSG)

    def get_order_details(self):
        """(加分題) 擷取畫面上的 Id 與 Amount"""
        info_text = self.get_text(self.CONFIRMATION_INFO)
        print(f"\n--- Order Details ---\n{info_text}\n---------------------")
        
        # 使用 Regex 提取特定欄位以便驗證或紀錄
        order_id = re.search(r"Id: (\d+)", info_text)
        amount = re.search(r"Amount: (\d+ \w+)", info_text)
        
        return {
            "id": order_id.group(1) if order_id else "Not Found",
            "amount": amount.group(1) if amount else "Not Found"
        }
