from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from pages.basepage import BasePage
import time

class AddToCartPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

# Locators
    search_box = (By.ID, "searchPlaceholder")
    product_item = (By.XPATH, "//a[@href[contains(., '/shop/product/')]]")
    add_to_cart_btn = (By.CLASS_NAME, "add-cart")

# Add to Cart Methods
    def search_product(self, product_name):
        """Search for a product by name"""
        print(f"Searching for product: {product_name}")
        self.send_keys(self.search_box, product_name)
        element = self.driver.find_element(*self.search_box)
        element.send_keys(Keys.ENTER)
        # Wait for results to load
        time.sleep(2)

    def select_first_product(self):
        """Click on the first product in search results"""
        print("Selecting first product...")
        self.click(self.product_item)

    def click_add_to_cart(self):
        """Click the Add to Cart button"""
        print("Clicking Add to Cart button...")
        self.click(self.add_to_cart_btn)

    def add_product_to_cart(self, product_name):
        """Complete flow: search product and add to cart"""
        self.search_product(product_name)
        self.select_first_product()
        self.click_add_to_cart()
