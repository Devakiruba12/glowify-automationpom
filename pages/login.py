from selenium.webdriver.common.by import By
from pages.basepage import BasePage

class LoginPage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)

# Locators
    email = (By.NAME, "email")
    password = (By.NAME, "password")
    logbtn = (By.XPATH, "//button[contains(text(), 'Login')]")

# Click Methods
    def enter_email(self):
        self.send_keys(self.email, "abi@example.com")
    def enter_password(self):
        self.send_keys(self.password, "password123")
    def click_regbutton(self):  
        self.click(self.logbtn)

        