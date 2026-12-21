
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

    driver.find_element(By.ID, "name").send_keys("Weak Password")
    driver.find_element(By.ID, "email").send_keys("weakpassword@example.com")
    driver.find_element(By.ID, "password").send_keys("weak")
    driver.find_element(By.ID, "confirmPassword").send_keys("weak")

    driver.find_element(By.ID, "registerButton").click()

    WebDriverWait(driver, 10).until(
        lambda d: d.find_element(By.ID, "message").text.strip() != ""
    )

    message = driver.find_element(By.ID, "message").text
    print("Actual message:", message)

    if "password" in message.lower():
        print("Weak password test passed!")
    else:
        print("Weak password test failed!")

finally:
    driver.quit()
