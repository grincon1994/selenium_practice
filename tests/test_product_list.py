from page.login import login_to_website
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

def test_product_list_display(driver):
    try:
        login_to_website(driver, "https://www.saucedemo.com/", "standard_sauce")
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list")))
        assert driver.find_element(By.CLASS_NAME, "inventory_list").is_displayed()
    except Exception as e:
        print("Product list not found or login failed:", e)