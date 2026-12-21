
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument("--user-data-dir=C:/Selenium/StudentProfile")
driver = webdriver.Chrome(options=options)

try:
    driver.get("http://127.0.0.1:5500/Websites/index.html")
    driver.maximize_window()

    print("Page title:", driver.title)

    driver.find_element(By.ID, "name").send_keys("Another Student")
    driver.find_element(By.ID, "email").send_keys("joe@example.com")
    driver.find_element(By.ID, "password").send_keys("Test@12345")
    driver.find_element(By.ID, "confirmPassword").send_keys("Test@12345")

    driver.find_element(By.ID, "registerButton").click()

    WebDriverWait(driver, 10).until(
        lambda d: d.find_element(By.ID, "message").text.strip() != ""
    )

    message = driver.find_element(By.ID, "message").text
    print("Actual message:", message)

    if "already registered" in message.lower():
        print("Duplicate email test passed!")
    else:
        print("Duplicate email test failed!")

finally:
    driver.quit()
