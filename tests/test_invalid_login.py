import pytest
from pages.login_page import LoginPage

def test_invalid_login_wrong_password(driver):
    login_page = LoginPage(driver)
    login_page.open("https://opensource-demo.orangehrmlive.com/")
    login_page.login("Admin", "wrongpassword")
    assert "Invalid credentials" in login_page.get_error_message()

def test_invalid_login_wrong_username(driver):
    login_page = LoginPage(driver)
    login_page.open("https://opensource-demo.orangehrmlive.com/")
    login_page.login("WrongUser", "admin123")
    assert "Invalid credentials" in login_page.get_error_message()
