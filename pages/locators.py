from selenium.webdriver.common.by import By


class Base:
    LOGIN = By.ID, "login_link"
    BASKET = By.CSS_SELECTOR, ".basket-mini a.btn"
    USER = By.CSS_SELECTOR, ".icon-user"


class Login:
    SIGN_IN = By.ID, "login_form"
    REGISTER = By.ID, "register_form"
    EMAIL = By.ID, "id_registration-email"
    PASSWORD = By.ID, "id_registration-password1"
    REPEAT = By.ID, "id_registration-password2"
    SUBMIT = By.CSS_SELECTOR, "#register_form button"


class Product:
    TITLE = By.CSS_SELECTOR, ".product_main h1"
    PRICE = By.CSS_SELECTOR, ".product_main .price_color"
    ADD = By.CSS_SELECTOR, "button.btn-add-to-basket"
    SUCCESS = By.CSS_SELECTOR, ".alert-success strong"
    TOTAL = By.CSS_SELECTOR, ".alert-info strong"


class Basket:
    ITEMS = By.CSS_SELECTOR, ".basket-items"
    EMPTY = By.CSS_SELECTOR, "#content_inner > p"
