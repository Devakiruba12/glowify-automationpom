from selenium.webdriver.common.by import By
from pages.basepage import BasePage
import time

class CheckoutPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

# Locators - Shipping Information
    first_name = (By.ID, "id_first_name")
    last_name = (By.ID, "id_last_name")
    email = (By.ID, "id_email")
    phone = (By.ID, "id_phone")
    address = (By.ID, "id_address")
    city = (By.ID, "id_city")
    state = (By.ID, "id_state")
    zip_code = (By.ID, "id_zip_code")
    country = (By.ID, "id_country")
    
# Locators - Payment Information
    card_number = (By.ID, "id_card_number")
    expiry_date = (By.ID, "id_expiry_date")
    cvv = (By.ID, "id_cvv")
    cardholder_name = (By.ID, "id_cardholder_name")
    
# Locators - Buttons
    place_order_btn = (By.XPATH, "//button[contains(text(), 'Place Order')]")
    proceed_checkout_btn = (By.CLASS_NAME, "checkout-btn")
    
# Locators - Verification
    order_success_msg = (By.CLASS_NAME, "alert-success")
    error_message = (By.CLASS_NAME, "alert-danger")
    order_total = (By.CLASS_NAME, "order-total")

# Shipping Information Methods
    def enter_first_name(self, first_name):
        """Enter first name"""
        print(f"Entering first name: {first_name}")
        self.send_keys(self.first_name, first_name)

    def enter_last_name(self, last_name):
        """Enter last name"""
        print(f"Entering last name: {last_name}")
        self.send_keys(self.last_name, last_name)

    def enter_email(self, email):
        """Enter email address"""
        print(f"Entering email: {email}")
        self.send_keys(self.email, email)

    def enter_phone(self, phone):
        """Enter phone number"""
        print(f"Entering phone: {phone}")
        self.send_keys(self.phone, phone)

    def enter_address(self, address):
        """Enter street address"""
        print(f"Entering address: {address}")
        self.send_keys(self.address, address)

    def enter_city(self, city):
        """Enter city"""
        print(f"Entering city: {city}")
        self.send_keys(self.city, city)

    def enter_state(self, state):
        """Enter state"""
        print(f"Entering state: {state}")
        self.send_keys(self.state, state)

    def enter_zip_code(self, zip_code):
        """Enter zip code"""
        print(f"Entering zip code: {zip_code}")
        self.send_keys(self.zip_code, zip_code)

    def enter_country(self, country):
        """Enter country"""
        print(f"Entering country: {country}")
        self.send_keys(self.country, country)

    def fill_shipping_information(self, shipping_data):
        """Fill all shipping information"""
        self.enter_first_name(shipping_data['first_name'])
        self.enter_last_name(shipping_data['last_name'])
        self.enter_email(shipping_data['email'])
        self.enter_phone(shipping_data['phone'])
        self.enter_address(shipping_data['address'])
        self.enter_city(shipping_data['city'])
        self.enter_state(shipping_data['state'])
        self.enter_zip_code(shipping_data['zip_code'])
        self.enter_country(shipping_data['country'])

# Payment Information Methods
    def enter_card_number(self, card_number):
        """Enter credit card number"""
        print(f"Entering card number: {card_number}")
        self.send_keys(self.card_number, card_number)

    def enter_expiry_date(self, expiry_date):
        """Enter card expiry date (MM/YY)"""
        print(f"Entering expiry date: {expiry_date}")
        self.send_keys(self.expiry_date, expiry_date)

    def enter_cvv(self, cvv):
        """Enter CVV"""
        print(f"Entering CVV: {cvv}")
        self.send_keys(self.cvv, cvv)

    def enter_cardholder_name(self, name):
        """Enter cardholder name"""
        print(f"Entering cardholder name: {name}")
        self.send_keys(self.cardholder_name, name)

    def fill_payment_information(self, payment_data):
        """Fill all payment information"""
        self.enter_card_number(payment_data['card_number'])
        self.enter_expiry_date(payment_data['expiry_date'])
        self.enter_cvv(payment_data['cvv'])
        self.enter_cardholder_name(payment_data['cardholder_name'])

# Order Methods
    def place_order(self):
        """Click the Place Order button"""
        print("Clicking Place Order button...")
        self.click(self.place_order_btn)
        time.sleep(2)

    def proceed_to_checkout(self):
        """Click Proceed to Checkout button"""
        print("Clicking Proceed to Checkout button...")
        self.click(self.proceed_checkout_btn)
        time.sleep(2)

# Verification Methods
    def is_checkout_page_loaded(self):
        """Check if checkout page is loaded"""
        try:
            return self.driver.find_element(*self.first_name).is_displayed()
        except:
            return False

    def get_order_success_message(self):
        """Get order success message"""
        try:
            return self.driver.find_element(*self.order_success_msg).text
        except:
            return None

    def get_error_message(self):
        """Get error message"""
        try:
            return self.driver.find_element(*self.error_message).text
        except:
            return None

    def get_order_total(self):
        """Get order total"""
        try:
            return self.driver.find_element(*self.order_total).text
        except:
            return None
