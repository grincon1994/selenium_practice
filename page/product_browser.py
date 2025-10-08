from page.login import login_to_website
from selenium.webdriver.common.by import By
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options


def browse_and_add_products(driver):
    login_to_website(driver, "https://www.saucedemo.com", "standard_user", "secret_sauce")
    products = driver.find_elements(By.CLASS_NAME, "inventory_item")

    product_list = []

    for product in products[:4]:
       item_name = product.find_element(By.CLASS_NAME, "inventory_item_name").text
       add_to_cart_button = product.find_element(By.CLASS_NAME, "btn_primary")
       add_to_cart_button.click()
       product_list.append(item_name)

    print(f"Added product to cart: {product_list}")





# if __name__ == "__main__":
#     options = Options()
#     options.add_argument("--headless")
#     driver = webdriver.Chrome(options=options)
#     try:
#         browse_and_add_products(driver)
#     finally:
#         driver.quit()