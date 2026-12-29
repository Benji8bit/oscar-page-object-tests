from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .locators import Base

ROOT = "https://selenium1py.pythonanywhere.com/"


class BasePage:
    def __init__(self, browser):
        self.browser = browser
        self.wait = WebDriverWait(browser, 12)

    def open(self):
        self.browser.get(ROOT + self.path)
        return self

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def should_have_login_link(self):
        assert self.visible(Base.LOGIN).is_displayed()

    def go_to_login(self):
        from .login_page import LoginPage
        self.click(Base.LOGIN)
        return LoginPage(self.browser)

    def go_to_basket(self):
        from .basket_page import BasketPage
        self.click(Base.BASKET)
        return BasketPage(self.browser)

    def should_be_authorized_user(self):
        assert self.visible(Base.USER).is_displayed()
