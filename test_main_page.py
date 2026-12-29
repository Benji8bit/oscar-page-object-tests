from pages.main_page import MainPage


class TestLoginFromMainPage:
    def test_guest_can_go_to_login_page(self, browser):
        MainPage(browser).open().go_to_login().should_be_login_page()

    def test_guest_should_see_login_link(self, browser):
        MainPage(browser).open().should_have_login_link()


def test_guest_cant_see_product_in_basket_opened_from_main_page(browser):
    MainPage(browser).open().go_to_basket().should_be_empty()
