from selenium import webdriver
from pages.registration import RegisterPage

def test_registration(setup):
    driver = setup
    driver.get("https://glowify-cosmetics-site.onrender.com/accounts/signup/")

    regpage = RegisterPage(driver)

    regpage.enter_fullname()
    regpage.enter_email()
    regpage.enter_password()
    regpage.click_regbutton()
    print("Successfully registered the user")


