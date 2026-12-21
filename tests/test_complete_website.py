from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_home_page_loads():

    options = Options()
    driver = webdriver.Chrome(options=options)

    try:
        driver.maximize_window()

        # Open Home Page
        driver.get("http://127.0.0.1:5500/Websites/home.html")

        # Verify page title
        assert driver.title == "Student Management System"

        # Verify main heading
        heading = driver.find_element(
            By.TAG_NAME, "h1"
        )

        assert heading.text == "Welcome to Student Management System"

        print("TC01 Passed: Home page loaded successfully!")

    finally:
        driver.quit()
def test_student_registration():

    options = Options()
    driver = webdriver.Chrome(options=options)

    try:
        driver.maximize_window()

        # Open the correct Student Registration Page
        driver.get("http://127.0.0.1:5500/Websites/index.html")

        # Enter student details
        driver.find_element(By.ID, "name").send_keys("Test Student")
        driver.find_element(By.ID, "email").send_keys("teststudent01@gmail.com")
        driver.find_element(By.ID, "password").send_keys("Test@123")
        driver.find_element(By.ID, "confirmPassword").send_keys("Test@123")

        # Submit registration
        driver.find_element(By.ID, "registerButton").click()

        # Verify registration result
        message = driver.find_element(By.ID, "message")

        assert message.text.strip() != "", (
            "Registration result message was not displayed."
        )

        print("TC02 Passed: Registration result message displayed!")
        print("Message:", message.text)

    finally:
        driver.quit()
def test_empty_student_registration():

    options = Options()
    driver = webdriver.Chrome(options=options)

    try:
        driver.maximize_window()

        # Open Registration Page
        driver.get("http://127.0.0.1:5500/Websites/index.html")

        # Click Register without entering details
        driver.find_element(By.ID, "registerButton").click()

        # Verify validation message
        message = driver.find_element(By.ID, "message")

        assert message.text.strip() != "", (
            "Validation message was not displayed!"
        )

        print("TC03 Passed: Empty registration validation works!")
        print("Message:", message.text)

    finally:
        driver.quit()
def test_duplicate_email_registration():

    options = Options()
    driver = webdriver.Chrome(options=options)

    try:
        driver.maximize_window()

        driver.get("http://127.0.0.1:5500/Websites/index.html")

        # Register the student for the first time
        driver.find_element(By.ID, "name").send_keys("Duplicate Test")
        driver.find_element(By.ID, "email").send_keys("duplicate01@gmail.com")
        driver.find_element(By.ID, "password").send_keys("Test@123")
        driver.find_element(By.ID, "confirmPassword").send_keys("Test@123")

        driver.find_element(By.ID, "registerButton").click()

        message = driver.find_element(By.ID, "message")

        assert "successful" in message.text.lower(), (
            f"First registration failed: {message.text}"
        )

        # Try registering again with the same email
        driver.find_element(By.ID, "name").send_keys("Another Student")
        driver.find_element(By.ID, "email").send_keys("duplicate01@gmail.com")
        driver.find_element(By.ID, "password").send_keys("Test@123")
        driver.find_element(By.ID, "confirmPassword").send_keys("Test@123")

        driver.find_element(By.ID, "registerButton").click()

        message = driver.find_element(By.ID, "message")

        assert "already registered" in message.text.lower(), (
            f"Duplicate email was not rejected: {message.text}"
        )

        print("TC04 Passed: Duplicate email registration rejected!")

    finally:
        driver.quit()
def test_student_login():

    options = Options()
    driver = webdriver.Chrome(options=options)

    try:
        driver.maximize_window()

        # Open Login Page
        driver.get("http://127.0.0.1:5500/Websites/login.html")

        # Enter valid login credentials
        driver.find_element(By.ID, "loginEmail").send_keys(
            "duplicate01@gmail.com"
        )
        driver.find_element(By.ID, "loginPassword").send_keys("Test@123")

        # Click Login
        driver.find_element(By.ID, "loginButton").click()

        # Verify successful login
        message = driver.find_element(By.ID, "loginMessage")

        assert message.text.strip() != "", (
            "Login result message was not displayed."
        )

        print("TC05 Login Result:", message.text)

    finally:
        driver.quit()
def test_invalid_student_login():

    driver = webdriver.Chrome()

    try:
        driver.get("http://127.0.0.1:5500/Websites/login.html")

        driver.find_element(By.ID, "loginName").send_keys("Wrong Student")
        driver.find_element(By.ID, "loginEmail").send_keys("wrong@gmail.com")
        driver.find_element(By.ID, "loginPassword").send_keys("Wrong@123")

        driver.find_element(By.ID, "loginButton").click()

        message = driver.find_element(By.ID, "loginMessage")

        assert "invalid" in message.text.lower()

        print("TC06 Passed: Invalid login credentials rejected!")

    finally:
        driver.quit()
def test_student_dashboard():

    driver = webdriver.Chrome()

    try:
        driver.get("http://127.0.0.1:5500/Websites/home.html")

        driver.execute_script("""
            localStorage.setItem("currentStudent", JSON.stringify({
                name: "Test Student",
                email: "dashboard@gmail.com"
            }));
        """)

        driver.get("http://127.0.0.1:5500/Websites/dashboard.html")

        WebDriverWait(driver, 5).until(
            EC.text_to_be_present_in_element(
                (By.ID, "studentName"), "Test Student"
            )
        )

        assert driver.find_element(By.ID, "studentEmail").text.find(
            "dashboard@gmail.com"
        ) != -1

        assert driver.find_element(By.ID, "totalBorrowed").is_displayed()
        assert driver.find_element(By.ID, "currentlyBorrowed").is_displayed()

        print("TC07 Passed: Student dashboard verified!")

    finally:
        driver.quit()
def test_dashboard_to_library_navigation():

    driver = webdriver.Chrome()

    try:
        driver.get("http://127.0.0.1:5500/Websites/home.html")

        driver.execute_script("""
            localStorage.setItem("currentStudent", JSON.stringify({
                name: "Test Student",
                email: "navigation@gmail.com"
            }));
        """)

        driver.get("http://127.0.0.1:5500/Websites/dashboard.html")

        driver.find_element(
            By.LINK_TEXT, "Library"
        ).click()

        WebDriverWait(driver, 5).until(
            EC.url_contains("library.html")
        )

        assert "Library Management" in driver.title

        print("TC08 Passed: Dashboard to Library navigation works!")

    finally:
        driver.quit()
def test_admin_login():

    driver = webdriver.Chrome()

    try:
        driver.get("http://127.0.0.1:5500/Websites/home.html")

        driver.execute_script("""
            localStorage.setItem("admins", JSON.stringify([{
                username: "Test Admin",
                email: "admin@gmail.com",
                password: "Admin@123"
            }]));
        """)

        driver.get("http://127.0.0.1:5500/Websites/admin.html")

        driver.find_element(By.ID, "adminEmail").send_keys(
            "admin@gmail.com"
        )

        driver.find_element(By.ID, "adminPassword").send_keys(
            "Admin@123"
        )

        driver.find_element(
            By.CSS_SELECTOR, "#adminLoginForm button[type='submit']"
        ).click()

        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located((By.ID, "adminDashboard"))
        )

        assert driver.find_element(
            By.ID, "adminDashboard"
        ).is_displayed()

        print("TC09 Passed: Admin login successful!")

    finally:
        driver.quit()
def test_admin_panel():

    driver = webdriver.Chrome()

    try:
        driver.get("http://127.0.0.1:5500/Websites/home.html")

        driver.execute_script("""
            localStorage.setItem("currentAdmin", JSON.stringify({
                username: "Test Admin",
                email: "admin@gmail.com"
            }));
        """)

        driver.get("http://127.0.0.1:5500/Websites/admin.html")

        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located((By.ID, "adminDashboard"))
        )

        assert driver.find_element(By.ID, "addBookForm").is_displayed()
        assert driver.find_element(By.ID, "addCategoryForm").is_displayed()
        assert driver.find_element(By.ID, "adminBookList")

    finally:
        driver.quit()
def test_add_book_category():

    driver = webdriver.Chrome()

    try:
        driver.get("http://127.0.0.1:5500/Websites/home.html")

        driver.execute_script("""
            localStorage.setItem("currentAdmin", JSON.stringify({
                username: "Test Admin",
                email: "admin@gmail.com"
            }));

            localStorage.setItem("bookCategories", JSON.stringify([
                "programming", "database", "science", "fiction"
            ]));
        """)

        driver.get("http://127.0.0.1:5500/Websites/admin.html")

        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located((By.ID, "adminDashboard"))
        )

        driver.find_element(By.ID, "categoryName").send_keys("selenium testing")
        driver.find_element(
            By.CSS_SELECTOR, "#addCategoryForm button[type='submit']"
        ).click()

        message = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located((By.ID, "categoryMessage"))
        )

        assert message.text.strip() != ""

    finally:
        driver.quit()
def test_add_book():

    driver = webdriver.Chrome()

    try:
        driver.get("http://127.0.0.1:5500/Websites/home.html")

        driver.execute_script("""
            localStorage.setItem("currentAdmin", JSON.stringify({
                username: "Test Admin",
                email: "admin@gmail.com"
            }));

            localStorage.setItem("bookCategories", JSON.stringify([
                "programming", "database", "science"
            ]));

            localStorage.setItem("libraryBooks", JSON.stringify([]));
        """)

        driver.get("http://127.0.0.1:5500/Websites/admin.html")

        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located((By.ID, "adminDashboard"))
        )

        driver.find_element(By.ID, "bookTitle").send_keys(
            "Selenium Automation Testing"
        )
        driver.find_element(By.ID, "bookAuthor").send_keys("John Smith")
        driver.find_element(By.ID, "bookCategory").send_keys("programming")

        driver.find_element(
            By.CSS_SELECTOR, "#addBookForm button[type='submit']"
        ).click()

        message = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located((By.ID, "addBookMessage"))
        )

        assert message.text.strip() != ""

    finally:
        driver.quit()
def test_add_book_empty_fields():

    driver = webdriver.Chrome()

    try:
        driver.get("http://127.0.0.1:5500/Websites/home.html")

        driver.execute_script("""
            localStorage.setItem("currentAdmin", JSON.stringify({
                username: "Test Admin",
                email: "admin@gmail.com"
            }));
        """)

        driver.get("http://127.0.0.1:5500/Websites/admin.html")

        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located((By.ID, "adminDashboard"))
        )

        form = driver.find_element(By.ID, "addBookForm")

        driver.find_element(
            By.CSS_SELECTOR, "#addBookForm button[type='submit']"
        ).click()

        assert driver.execute_script(
            "return arguments[0].checkValidity();", form
        ) is False

    finally:
        driver.quit()
def test_search_book_by_title():

    driver = webdriver.Chrome()

    try:
        driver.get("http://127.0.0.1:5500/Websites/home.html")

        driver.execute_script("""
            localStorage.setItem("libraryBooks", JSON.stringify([
                {
                    "id": 101,
                    "title": "Python Programming",
                    "author": "John Smith",
                    "category": "programming"
                },
                {
                    "id": 102,
                    "title": "Database Management",
                    "author": "David Miller",
                    "category": "database"
                }
            ]));
        """)

        driver.get("http://127.0.0.1:5500/Websites/library.html")

        driver.find_element(By.ID, "searchBook").send_keys(
            "Python Programming"
        )

        WebDriverWait(driver, 5).until(
            lambda d: "Python Programming" in
            d.find_element(By.ID, "bookContainer").text
        )

        results = driver.find_element(By.ID, "bookContainer").text

        assert "Python Programming" in results
        assert "Database Management" not in results

    finally:
        driver.quit()
def test_borrow_and_return_book():

    driver = webdriver.Chrome()

    try:
        driver.get("http://127.0.0.1:5500/Websites/home.html")

        driver.execute_script("""
            localStorage.setItem("currentStudent", JSON.stringify({
                name: "Test Student",
                email: "borrow@gmail.com"
            }));

            localStorage.setItem("borrowedBooks", JSON.stringify([]));

            localStorage.setItem("libraryBooks", JSON.stringify([
                {
                    "id": 201,
                    "title": "Python Programming",
                    "author": "John Smith",
                    "category": "programming"
                }
            ]));
        """)

        # Open Library page
        driver.get("http://127.0.0.1:5500/Websites/library.html")

        # Borrow book
        borrow_button = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".borrow-button"))
        )
        borrow_button.click()

        WebDriverWait(driver, 5).until(EC.alert_is_present())
        driver.switch_to.alert.accept()

        # Verify borrowed book
        borrowed = driver.execute_script(
            "return JSON.parse(localStorage.getItem('borrowedBooks'));"
        )
        assert len(borrowed) == 1

        # Open My Books page
        driver.get("http://127.0.0.1:5500/Websites/my-books.html")

        # Return book
        return_button = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".return-button"))
        )
        return_button.click()

        # Handle confirmation alert
        WebDriverWait(driver, 5).until(EC.alert_is_present())
        confirmation_alert = driver.switch_to.alert

        assert "Are you sure" in confirmation_alert.text
        confirmation_alert.accept()

        # Handle success alert
        WebDriverWait(driver, 5).until(EC.alert_is_present())
        success_alert = driver.switch_to.alert

        assert success_alert.text == "Book returned successfully!"
        success_alert.accept()

        # Verify book is returned
        borrowed = driver.execute_script(
            "return JSON.parse(localStorage.getItem('borrowedBooks'));"
        )

        assert len(borrowed) == 0

    finally:
        driver.quit()