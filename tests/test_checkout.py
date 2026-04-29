from selenium import webdriver
from pages.addtocart import AddToCartPage
from pages.checkout import CheckoutPage
import time

# Test Data
shipping_data = {
    'first_name': 'John',
    'last_name': 'Doe',
    'email': 'john.doe@example.com',
    'phone': '9876543210',
    'address': '123 Main Street',
    'city': 'New York',
    'state': 'NY',
    'zip_code': '10001',
    'country': 'United States'
}

payment_data = {
    'card_number': '4532015112830366',
    'expiry_date': '12/25',
    'cvv': '123',
    'cardholder_name': 'John Doe'
}

def test_complete_checkout_flow(setup):
    """Test complete checkout flow: add product, proceed to checkout"""
    driver = setup
    
    # Go to home page
    driver.get("https://glowify-cosmetics-site.onrender.com/")
    time.sleep(3)
    
    # Add product to cart
    cart_page = AddToCartPage(driver)
    cart_page.add_product_to_cart("Perfume")
    print("✓ Product added to cart")
    
    time.sleep(2)
    
    # Navigate to cart/checkout
    driver.get("https://glowify-cosmetics-site.onrender.com/shop/cart/")
    time.sleep(3)
    
    # Click proceed to checkout button
    checkout = CheckoutPage(driver)
    checkout.proceed_to_checkout()
    print("✓ Proceeded to checkout")
    
    time.sleep(3)
    
    # If on checkout page (logged in), fill shipping and payment
    if checkout.is_checkout_page_loaded():
        print("✓ Checkout page loaded")
        
        checkout.fill_shipping_information(shipping_data)
        print("✓ Shipping information filled")
        
        checkout.fill_payment_information(payment_data)
        print("✓ Payment information filled")
        
        checkout.place_order()
        print("✓ Order placed")
        
        success_msg = checkout.get_order_success_message()
        if success_msg:
            print(f"✓ Order successful: {success_msg}")
    else:
        print("Not on checkout page - may need to login first")
