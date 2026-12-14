from selenium.webdriver.common.by import By


def login(driver, base_url):
    driver.get(base_url)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()


def test_inventory_products_are_displayed(driver, base_url):
    login(driver, base_url)

    products = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(products) > 0

    first_product_name = products[0].find_element(
        By.CLASS_NAME, "inventory_item_name"
    )
    first_product_price = products[0].find_element(
        By.CLASS_NAME, "inventory_item_price"
    )
    assert first_product_name.is_displayed()
    assert first_product_price.is_displayed()
