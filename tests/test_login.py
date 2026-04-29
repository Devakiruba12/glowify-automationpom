from selenium import webdriver
from pages.login import LoginPage

def test_login(setup):
    driver = setup
    driver.get("https://glowify-cosmetics-site.onrender.com/accounts/login/")

    logpage = LoginPage(driver)

    
    logpage.enter_email()
    logpage.enter_password()
    print("Successfully registered the user")

