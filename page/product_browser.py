from page.login import login_to_website
from selenium.webdriver.common.by import By
from selenium import webdriver

def browse_products(driver):
    # Function to navigate through product listings
    login_to_website(driver, "https://www.saucedemo.com", "standard_user", "secret_sauce")
    products = driver.find_elements(By.CLASS_NAME, "inventory_list")

    for product in products:
        print(product.text)




if __name__ == "__main__":
    driver = webdriver.Chrome()
    try:
        browse_products(driver)
    finally:
        driver.quit()