from page.login import login_to_website
from page.checkout_flow import browse_and_add_products, go_to_checkout, fill_information, finish_checkout, skipping_information
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_browse_and_add_products(driver):
   # Function to navigate through product listings
   login_to_website(driver, "https://www.saucedemo.com", "standard_user", "secret_sauce")
   product_list = browse_and_add_products(driver, count=3)
   assert len(product_list) == 3

def test_go_to_checkout(driver):
    login_to_website(driver, "https://www.saucedemo.com", "standard_user", "secret_sauce")
    browse_and_add_products(driver, count=3)
    go_to_checkout(driver)
    # If we got here without exceptions, first-name is visible via helper's wait
    assert driver.find_element(By.ID, "first-name").is_displayed()

def test_fill_and_finish_checkout(driver):
   login_to_website(driver, "https://www.saucedemo.com", "standard_user", "secret_sauce")
   browse_and_add_products(driver, count=3)
   go_to_checkout(driver)
   fill_information(driver, "John", "Doe", "12345")
   finish_checkout(driver)

def test_skipping_information(driver):
   skipping_information(driver)
   error = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "h3[data-test='error']")))
   assert error.is_displayed()

        
  
