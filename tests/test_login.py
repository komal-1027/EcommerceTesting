import pytest
from pages.login_page import LoginPage

def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open("https://opensource-demo.orangehrmlive.com/")
    login_page.login("Admin", "admin123")
    assert login_page.is_dashboard_displayed()
