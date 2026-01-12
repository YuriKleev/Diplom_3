import pytest

from selenium import webdriver

from urls import MAIN_PAGE_URL


@pytest.fixture(params=["chrome", "firefox"], scope="function")
def driver(request):
    browser = request.param
    if browser == "chrome":
        browser = webdriver.Chrome()
    elif browser == "firefox":
        browser = webdriver.Firefox()

    browser.get(MAIN_PAGE_URL)

    yield browser

    browser.quit()
