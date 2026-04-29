from selenium.webdriver.common.by import By
from pages.basepage import BasePage

class RegisterPage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)

# Locators
    
    fullname = (By.ID, "name")
    email = (By.ID, "email")
    password = (By.ID, "password")
    regbutton = (By.XPATH, "//button[contains(text(), 'Register')]")


# Click Methods

    def enter_fullname(self):
       self.send_keys(self.fullname, "Abi")
    def enter_email(self):
        self.send_keys(self.email, "abi@example.com")
    def enter_password(self):
        self.send_keys(self.password, "password123")
    def click_regbutton(self):  
        self.click(self.regbutton)


   

