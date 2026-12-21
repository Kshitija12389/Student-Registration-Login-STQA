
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

    driver.find_element(By.ID, "name").send_keys("Test Student")
    driver.find_element(By.ID, "email").send_keys("mismatch@example.com")
    driver.find_element(By.ID, "password").send_keys("Test@12345")
    driver.find_element(By.ID, "confirmPassword").send_keys("Wrong@12345")

    driver.find_element(By.ID, "registerButton").click()

    WebDriverWait(driver, 10).until(
        lambda d: d.find_element(By.ID, "message").text.strip() != ""
    )

    message = driver.find_element(By.ID, "message").text
    print("Actual message:", message)

    if "password" in message.lower() and (
        "match" in message.lower() or "same" in message.lower()
    ):
        print("Password mismatch test passed!")
    else:
        print("Password mismatch test failed!")

finally:
    driver.quit()
