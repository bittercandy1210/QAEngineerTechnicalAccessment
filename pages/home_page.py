from selenium.webdriver.common.by import By
from .base_page import BasePage

class HomePage(BasePage):
    URL = "https://www.demoblaze.com/"
    # Locators
    LAPTOPS_CATEGORY = (By.LINK_TEXT, "Laptops")
    PRODUCT_SONY_VAIO = (By.LINK_TEXT, "Sony vaio i5")

    def open(self):
        self.driver.get(self.URL)

    def go_to_laptops_and_select_product(self):
        self.click(self.LAPTOPS_CATEGORY)
        self.click(self.PRODUCT_SONY_VAIO)
