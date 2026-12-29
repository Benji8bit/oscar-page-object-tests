import secrets
from uuid import uuid4

import pytest

from pages.login_page import LoginPage
from pages.product_page import ProductPage


@pytest.fixture
def product(browser):
    return ProductPage(browser).open()


@pytest.mark.need_review
def test_guest_can_add_product_to_basket(product):
    product.add_product()
    product.should_confirm_purchase_details()


@pytest.mark.need_review
def test_guest_cant_see_product_in_basket_opened_from_product_page(product):
    product.go_to_basket().should_be_empty()


@pytest.mark.need_review
def test_guest_can_go_to_login_page_from_product_page(product):
    product.go_to_login().should_be_login_page()


def test_guest_should_see_login_link_on_product_page(product):
    product.should_have_login_link()


def test_guest_cant_see_success_message(product):
    product.should_have_no_success_message()


@pytest.mark.xfail(reason="Adding a product displays a confirmation", raises=AssertionError)
def test_guest_cant_see_success_message_after_adding_product_to_basket(product):
    product.add_product()
    product.should_have_no_success_message()


@pytest.mark.xfail(reason="The notification stays visible", raises=AssertionError)
def test_message_disappeared_after_adding_product_to_basket(product):
    product.add_product()
    product.should_hide_success_message()


class TestUserAddToBasketFromProductPage:
    @pytest.fixture(autouse=True)
    def setup(self, browser):
        email = f"qa-{uuid4().hex}@example.com"
        LoginPage(browser).open().register(email, secrets.token_urlsafe(24))

    @pytest.mark.need_review
    def test_user_can_add_product_to_basket(self, product):
        product.add_product()
        product.should_confirm_purchase_details()

    def test_user_cant_see_success_message(self, product):
        product.should_have_no_success_message()
