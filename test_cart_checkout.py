from selenium.webdriver.common.by import By


def login(driver, base_url):
    driver.get(base_url)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()


def test_add_product_to_cart(driver, base_url):
    login(driver, base_url)
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert cart_badge.text == "1"


def test_remove_product_from_cart(driver, base_url):
    login(driver, base_url)
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    driver.find_element(By.ID, "remove-sauce-labs-backpack").click()

    assert len(driver.find_elements(By.CLASS_NAME, "cart_item")) == 0


def test_checkout_and_order_confirmation(driver, base_url):
    login(driver, base_url)
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    driver.find_element(By.ID, "checkout").click()

    driver.find_element(By.ID, "first-name").send_keys("Test")
    driver.find_element(By.ID, "last-name").send_keys("User")
    driver.find_element(By.ID, "postal-code").send_keys("400001")
    driver.find_element(By.ID, "continue").click()

    assert "checkout-step-two.html" in driver.current_url
    assert len(driver.find_elements(By.CLASS_NAME, "cart_item")) == 1

    driver.find_element(By.ID, "finish").click()
    confirmation = driver.find_element(By.CLASS_NAME, "complete-header")
    assert confirmation.text == "Thank you for your order!"
