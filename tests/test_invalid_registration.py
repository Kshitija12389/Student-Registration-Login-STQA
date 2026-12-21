
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()

try:
    driver.get("http://127.0.0.1:5500/Websites/index.html")
    driver.maximize_window()

    print("Page title:", driver.title)

    # Find registration form
    form = driver.find_element(By.ID, "registrationForm")
    print("Registration form found!")

    # Enter test details
    driver.find_element(By.ID, "name").send_keys("Rahul Sharma")
    driver.find_element(By.ID, "email").send_keys("studentexample.com")
    driver.find_element(By.ID, "password").send_keys("Test12345")
    driver.find_element(By.ID, "confirmPassword").send_keys("Test12345")

    # Submit registration form
    driver.find_element(By.ID, "registerButton").click()

    # Wait for validation message
    try:
        WebDriverWait(driver, 5).until(
            lambda d: d.find_element(By.ID, "message").text.strip() != ""
        )

        actual_message = driver.find_element(By.ID, "message").text
        print("Actual message:", actual_message)

        if "email" in actual_message.lower() or "invalid" in actual_message.lower():
            print("Invalid registration test passed!")
        else:
            print("Invalid registration test failed!")

    except Exception:
        print("No validation message appeared.")
        print("Current message:",
              driver.find_element(By.ID, "message").text)
        print("Email value:",
              driver.find_element(By.ID, "email").get_attribute("value"))

finally:
    driver.quit()
