import pytest
from selenium import webdriver

@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.maximize_window()
    # driver.get("https://glowify-cosmetics-site.onrender.com/accounts/signup/")
    yield driver
    driver.quit()

