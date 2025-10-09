from page.login import login_to_website
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options


def browse_and_add_products(driver, count=3):
    login_to_website(driver, "https://www.saucedemo.com", "standard_user", "secret_sauce")
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item")))
    products = driver.find_elements(By.CLASS_NAME, "inventory_item")

    product_list = []

    for product in products[:count]:
       item_name = product.find_element(By.CLASS_NAME, "inventory_item_name").text
       add_to_cart_button = product.find_element(By.CLASS_NAME, "btn_primary")
       add_to_cart_button.click()
       product_list.append(item_name)
    return product_list


def go_to_checkout(driver):
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "checkout"))).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "first-name")))


def fill_information(driver, first_name, last_name, postal_code):
    driver.find_element(By.ID, "first-name").send_keys(first_name)
    driver.find_element(By.ID, "last-name").send_keys(last_name)
    driver.find_element(By.ID, "postal-code").send_keys(postal_code)
    driver.find_element(By.ID, "continue").click()

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "finish")))

def finish_checkout(driver):
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "finish"))).click()
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
    )

#Invalid Scenario

def skipping_information(driver):
    login_to_website(driver, "https://www.saucedemo.com", "standard_user", "secret_sauce")
    browse_and_add_products(driver, count=1)
    go_to_checkout(driver)
    driver.find_element(By.ID, "continue").click()
  






# if __name__ == "__main__":
#     options = Options()
#     options.add_argument("--headless")
#     driver = webdriver.Chrome(options=options)
#     try:
#         browse_and_add_products(driver)
#         checkout(driver)
#         fill_information(driver, "John", "Doe", "12345")
#         skipping_information(driver)
#     finally:
#         driver.quit()