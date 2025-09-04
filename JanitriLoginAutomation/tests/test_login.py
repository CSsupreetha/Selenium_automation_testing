import pytest
from pages.login_page import LoginPage
from base.base_test import BaseTest
from selenium.webdriver.common.by import By

class TestLogin(BaseTest):

    def test_login_button_disabled_when_fields_empty(self):
        login = LoginPage(self.driver)
        assert not login.is_login_button_enabled(), "Login button should be disabled with empty fields"

    def test_invalid_login_shows_error_msg(self):
        login = LoginPage(self.driver)
        login.enter_user_id("invalid@test.com")
        login.enter_password("wrongpass")
        login.click_login()
        assert len(login.get_error_message()) > 0, "Error message should be displayed for invalid login"

    def test_password_masked_by_default(self):
        login = LoginPage(self.driver)
        login.enter_password("Test@123")
        field_type = self.driver.find_element(By.NAME, "password").get_attribute("type")
        assert field_type == "password", "Password should be masked by default"

    def test_password_visibility_toggle(self):
        login = LoginPage(self.driver)
        login.enter_password("Test@123")
        login.toggle_password_visibility()
        field_type = self.driver.find_element(By.NAME, "password").get_attribute("type")
        assert field_type == "text", "Password should be visible after toggle"
