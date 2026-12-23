from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import openpyxl
import time
import pytest

workbook=openpyxl.load_workbook(r'C:\Users\skani\OneDrive\Documents\HCL Testing\Book1.xlsx')

login_data=workbook["Login"]
cus=workbook["Sheet2"]
cus_data=[]
login=[]
for row in range(2,login_data.max_row+1):
    username=login_data.cell(row,1).value
    password=login_data.cell(row,2).value
    login.append((username,password))
for row in range(2,cus.max_row+1):
    firstname=cus.cell(row,1).value
    lastname=cus.cell(row,2).value
    postalcode=cus.cell(row,3).value
    cus_data.append((firstname,lastname,postalcode))
workbook.close()


@pytest.mark.parametrize("username,password", login)

def test_login(username,password):
    driver=None
    try:   
        driver = webdriver.Chrome()
        driver.get("https://www.saucedemo.com/")
        driver.maximize_window()

        wait = WebDriverWait(driver, 10)
        obj = Cart(driver, wait)
        obj.login_in(username,password)

        if "inventory.html" in driver.current_url:
            print(username,"Logged in Successfully")
        else:
            err=driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
            print(username,err.text)
    
        
    finally:
            if driver is not None:
                driver.quit()

@pytest.mark.parametrize("firstname,lastname,postalcode",cus_data)
def test_cus(firstname,lastname,postalcode,username,password):
    try:   
        driver = webdriver.Chrome()
        driver.get("https://www.saucedemo.com/")
        driver.maximize_window()
    
        wait = WebDriverWait(driver, 10)
    
        obj = Cart(driver, wait)
        
        obj.login_in(username,password)
        assert "inventory.html" in driver.current_url,"login Failed"

    
        obj.add_to_cart()
        obj.open_cart()
        obj.continue_shopping()
        obj.open_cart()
        obj.checkout()
        obj.cus_detail(firstname,lastname,postalcode)
        if "checkout-step-two.html" in driver.current_url:
            print(firstname,"Checkout success")
        else:
            err=driver.find_element(By.XPATH,'//*[@id="checkout_info_container"]/div/form/div[1]/div[4]/h3')
            print(err.text)
        obj.finish()
        obj.back_home()
        
        obj.log_out()
        print("successfull")
    finally:
        driver.quit()

class Cart:
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def login_in(self,username,password):
        self.wait.until(EC.visibility_of_element_located(
            (By.NAME, "user-name"))).send_keys(username)
        time.sleep(3)

        self.wait.until(EC.visibility_of_element_located(
            (By.NAME, "password"))).send_keys(password)
        time.sleep(3)
        self.wait.until(EC.element_to_be_clickable(
            (By.ID, "login-button"))).click()
        time.sleep(3)      
        
        if "inventory.html" in self.driver.current_url:
            print(username,"You logged in successfully")
        else:
            error=self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
            print(username,error.text)
      

    def add_to_cart(self):
        self.wait.until(EC.element_to_be_clickable(
            (By.ID, "add-to-cart-sauce-labs-backpack"))).click()
        time.sleep(3)

        print("Product added to cart")

    def open_cart(self):
        self.wait.until(EC.element_to_be_clickable(
            (By.CLASS_NAME, "shopping_cart_link"))).click()
        time.sleep(3) 

        print("Cart opened successfully")

    def continue_shopping(self):
        self.wait.until(EC.element_to_be_clickable(
            (By.ID, "continue-shopping"))).click()
        time.sleep(3)
        print("Continue shopping successful")

    def checkout(self):
        self.wait.until(EC.element_to_be_clickable(
            (By.ID, "checkout"))).click()
        time.sleep(3)
        print("Checkout successful")

    def cus_detail(self,firstname,lastname,postalcode):
        self.wait.until(EC.visibility_of_element_located(
            (By.ID, "first-name"))).send_keys(str(firstname))
        time.sleep(3)

        self.wait.until(EC.visibility_of_element_located(
            (By.ID, "last-name"))).send_keys(str(lastname))
        time.sleep(3)

        self.wait.until(EC.visibility_of_element_located(
            (By.ID, "postal-code"))).send_keys(str(postalcode))

        self.wait.until(EC.element_to_be_clickable(
            (By.ID, "continue"))).click()

        assert self.wait.until(EC.visibility_of_element_located(
            (By.ID, "finish")))

        print("Customer details entered successfully")

    def finish(self):
        self.wait.until(EC.element_to_be_clickable(
            (By.ID, "finish"))).click()

        print("Order completed successfully")

    def back_home(self):
        self.wait.until(EC.element_to_be_clickable(
            (By.ID, "back-to-products"))).click()

        assert self.wait.until(EC.visibility_of_element_located(
            (By.CLASS_NAME, "inventory_list")))

        print("Returned to home page")

    def log_out(self):
        self.wait.until(EC.element_to_be_clickable(
            (By.ID, "react-burger-menu-btn"))).click()
        time.sleep(3)

        self.wait.until(EC.element_to_be_clickable(
            (By.ID, "logout_sidebar_link"))).click()
        time.sleep(3)

        assert self.wait.until(EC.visibility_of_element_located(
            (By.ID, "login-button")))
        time.sleep(3)

        print("Logout successful")


