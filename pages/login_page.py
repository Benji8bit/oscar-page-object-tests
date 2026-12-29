from .base_page import BasePage
from .locators import Login


class LoginPage(BasePage):
    path = "accounts/login/"

    def should_be_login_page(self):
        assert "/login/" in self.browser.current_url
        assert self.visible(Login.SIGN_IN).is_displayed()
        assert self.visible(Login.REGISTER).is_displayed()

    def register(self, email, password):
        self.visible(Login.EMAIL).send_keys(email)
        self.visible(Login.PASSWORD).send_keys(password)
        self.visible(Login.REPEAT).send_keys(password)
        self.click(Login.SUBMIT)
        self.should_be_authorized_user()
