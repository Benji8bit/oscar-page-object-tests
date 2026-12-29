import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption("--language", default="en", help="Preferred browser language")
    parser.addoption("--headless", action="store_true", help="Run without a window")


@pytest.fixture
def browser(request):
    language = request.config.getoption("--language")
    options = webdriver.ChromeOptions()
    options.add_experimental_option("prefs", {"intl.accept_languages": language})
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    try:
        yield driver
    finally:
        driver.quit()
