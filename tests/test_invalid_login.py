
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()

try:
    driver.get("http://127.0.0.1:5500/Websites/login.html")
    driver.maximize_window()

    # Enter all three fields
    driver.find_element(By.ID, "loginName").send_keys("Rahul Sharma")

    driver.find_element(By.ID, "loginEmail").send_keys(
        "studentexample.com"
    )

    driver.find_element(By.ID, "loginPassword").send_keys(
        "Test@12345"
    )

    # Verify entered values
    print("Name:", driver.find_element(By.ID, "loginName").get_attribute("value"))
    print("Email:", driver.find_element(By.ID, "loginEmail").get_attribute("value"))
    print("Password entered:",
          bool(driver.find_element(By.ID, "loginPassword").get_attribute("value")))

    # Submit login form
    driver.find_element(By.ID, "loginButton").click()

    # Wait for validation message
    WebDriverWait(driver, 5).until(
        lambda d: d.find_element(By.ID, "loginMessage").text.strip() != ""
    )

    actual_message = driver.find_element(
        By.ID, "loginMessage"
    ).text

    print("Actual message:", actual_message)

    if actual_message == "Please enter a valid email address.":
        print("Invalid email validation test passed!")
    else:
        print("Invalid email validation test failed!")

finally:
    driver.quit()
