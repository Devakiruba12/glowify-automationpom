from selenium import webdriver
from pages.searchproduct import SearchPage

def test_searchproduct(setup):
    driver = setup
    driver.get("https://glowify-cosmetics-site.onrender.com/")

    searchpage = SearchPage(driver)

    
    searchpage.enter_search()
    
    # print("Successfully registered the user")

