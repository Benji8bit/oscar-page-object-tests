from .base_page import BasePage
from .locators import Basket


class BasketPage(BasePage):
    def should_be_empty(self):
        message = self.visible(Basket.EMPTY).text
        assert not self.browser.find_elements(*Basket.ITEMS)
        assert "Your basket is empty" in message, message
