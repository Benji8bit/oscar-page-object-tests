from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .base_page import BasePage
from .locators import Product


class ProductPage(BasePage):
    path = "catalogue/coders-at-work_207/"

    def add_product(self):
        self.title = self.visible(Product.TITLE).text
        self.price = self.visible(Product.PRICE).text
        self.click(Product.ADD)

    def should_confirm_purchase_details(self):
        assert self.visible(Product.SUCCESS).text == self.title
        assert self.visible(Product.TOTAL).text == self.price

    def should_have_no_success_message(self):
        self.visible(Product.ADD)
        try:
            WebDriverWait(self.browser, 3).until(
                EC.visibility_of_element_located(Product.SUCCESS)
            )
        except TimeoutException:
            return
        raise AssertionError("Unexpected success notification")

    def should_hide_success_message(self):
        self.visible(Product.SUCCESS)
        try:
            self.wait.until(EC.invisibility_of_element_located(Product.SUCCESS))
        except TimeoutException:
            raise AssertionError("Success notification stayed visible") from None
