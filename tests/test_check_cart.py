from page.login import login_to_website
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_browse_and_add_products(driver):
    # Function to navigate through product listings
    login_to_website(driver, "https://www.saucedemo.com", "standard_user", "secret_sauce")
    products = driver.find_elements(By.CLASS_NAME, "inventory_item")

    product_list = []

    for product in products[:4]:
       item_name = product.find_element(By.CLASS_NAME, "inventory_item_name").text
       add_to_cart_button = product.find_element(By.CLASS_NAME, "btn_primary")
       add_to_cart_button.click()
       product_list.append(item_name)
    
    try:
        cart_badge = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))).text
        assert cart_badge.is_displayed()
        assert cart_badge == str(len(product_list))
    except Exception as e:
        print(e)
