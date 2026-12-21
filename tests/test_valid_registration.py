
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import uuid


def test_valid_registration():

    options = Options()
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 10)

    try:
        driver.maximize_window()

        # Generate unique email
        unique_id = uuid.uuid4().hex[:8]
        email = f"student_{unique_id}@example.com"

        # STEP 1: Open registration page
        driver.get("http://127.0.0.1:5500/Websites/index.html")

        print("Registration page opened successfully!")

        # STEP 2: Verify registration form
        driver.find_element(By.ID, "registrationForm")

        print("Registration form found successfully!")

        # STEP 3: Enter student details
        driver.find_element(By.ID, "name").send_keys("joey")
        driver.find_element(By.ID, "email").send_keys(email)
        driver.find_element(By.ID, "password").send_keys("Test@12345")
        driver.find_element(By.ID, "confirmPassword").send_keys("Test@12345")

        # STEP 4: Click Register
        driver.find_element(By.ID, "registerButton").click()

        # STEP 5: Verify successful registration
        wait.until(
            EC.text_to_be_present_in_element(
                (By.ID, "message"),
                "Registration successful! You can now log in."
            )
        )

        actual_message = driver.find_element(By.ID, "message").text

        assert actual_message == "Registration successful! You can now log in."

        print("Valid registration test passed!")

    finally:
        driver.quit()
