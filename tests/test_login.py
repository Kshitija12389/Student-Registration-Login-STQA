
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import uuid


def test_login():

    options = Options()
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 10)

    try:
        driver.maximize_window()

        # Generate unique student details
        unique_id = uuid.uuid4().hex[:8]
        email = f"joey_{unique_id}@example.com"

        # STEP 1: Open registration page
        driver.get("http://127.0.0.1:5500/Websites/index.html")

        print("Registration page opened successfully!")

        # STEP 2: Register student
        driver.find_element(By.ID, "name").send_keys("joey")
        driver.find_element(By.ID, "email").send_keys(email)
        driver.find_element(By.ID, "password").send_keys("chandler@123")
        driver.find_element(By.ID, "confirmPassword").send_keys("chandler@123")

        driver.find_element(By.ID, "registerButton").click()

        # Verify registration
        wait.until(
            EC.text_to_be_present_in_element(
                (By.ID, "message"),
                "Registration successful! You can now log in."
            )
        )

        print("Student registration test passed!")

        # STEP 3: Open login page
        driver.get("http://127.0.0.1:5500/Websites/login.html")

        print("Login page opened successfully!")

        # STEP 4: Enter login details
        driver.find_element(By.ID, "loginName").send_keys("joey")
        driver.find_element(By.ID, "loginEmail").send_keys(email)
        driver.find_element(By.ID, "loginPassword").send_keys("chandler@123")

        # STEP 5: Click Login
        driver.find_element(By.ID, "loginButton").click()

        # STEP 6: Verify login
        wait.until(
            EC.url_contains("dashboard.html")
        )

        assert "dashboard.html" in driver.current_url

        print("Valid login test passed!")

    finally:
        driver.quit()
