
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument("--user-data-dir=C:/Selenium/StudentProfile")
driver = webdriver.Chrome(options=options)

try:
    driver.get("http://127.0.0.1:5500/Websites/login.html")
    driver.maximize_window()

    driver.find_element(By.ID, "loginName").send_keys("joey")
    driver.find_element(By.ID, "loginEmail").send_keys("joe@example.com")
    driver.find_element(By.ID, "loginPassword").send_keys("Wrong@12345")

    driver.find_element(By.ID, "loginButton").click()

    WebDriverWait(driver, 10).until(
        lambda d: d.find_element(By.ID, "loginMessage").text.strip() != ""
    )

    message = driver.find_element(By.ID, "loginMessage").text
    print("Actual message:", message)

    expected = "Invalid name, email, or password. Please check your details."

    if message == expected:
        print("Wrong password test passed!")
    else:
        print("Wrong password test failed!")

finally:
    driver.quit()
