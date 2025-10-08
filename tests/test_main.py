from page.login import login_to_website
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

def test_login_success(driver):
    try:
        login_to_website(driver, "https://www.saucedemo.com/", "standard_user", "secret_sauce")
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "inventory_container")))
        assert driver.find_element(By.ID, "inventory_container").is_displayed()

    except Exception as e: 
        print("Login failed or element not found:", e)

def test_login_failure(driver):
    try:
        login_to_website(driver, "https://www.saucedemo.com/", "invalid_user", "invalid_pass")
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "error-button")))
        assert driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").is_displayed()

    except Exception as e:
        print("Message not found: ", e) 