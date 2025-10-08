from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_input = (By.NAME, "username")
        self.password_input = (By.NAME, "password")
        self.login_button = (By.XPATH, "//button[@type='submit']")
        self.error_message = (By.XPATH, "//p[contains(@class, 'oxd-alert-content-text')]")

    def open(self, url):
        self.driver.get(url)

    def login(self, username, password):
        self.driver.find_element(*self.username_input).send_keys(username)
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.login_button).click()

    def get_error_message(self):
        try:
            element = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.error_message)
            )
            return element.text
        except:
            return ""

    def is_dashboard_displayed(self):
        """Check if the dashboard header is visible after successful login."""
        try:
            dashboard_header = (By.XPATH, "//h6[text()='Dashboard']")
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(dashboard_header)
            )
            return True
        except:
            return False
