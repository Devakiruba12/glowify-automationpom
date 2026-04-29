from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from pages.addtocart import AddToCartPage
import time

def test_addtocart(setup):
    """Test adding a product to cart"""
    driver = setup
    driver.get("https://glowify-cosmetics-site.onrender.com/")
    
    # Wait for page to load
    time.sleep(3)
    
    cart_page = AddToCartPage(driver)
    
    # Search and add product to cart
    cart_page.add_product_to_cart("Perfume")
