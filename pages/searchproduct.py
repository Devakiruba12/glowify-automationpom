from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.basepage import BasePage

class SearchPage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)

# Locators

    searchbox = (By.ID, "searchPlaceholder")

# Click Methods

    def enter_search(self):  
        element = self.send_keys(self.searchbox,"Perfume")
        element.send_keys(Keys.ENTER)
