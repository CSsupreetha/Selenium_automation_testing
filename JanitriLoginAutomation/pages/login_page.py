from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        # 🔎 Update these locators after inspecting the login page
        self.user_id = (By.NAME, "username")
        self.password = (By.NAME, "password")
        self.login_button = (By.XPATH, "//button[contains(text(),'Login')]")
        self.eye_icon = (By.XPATH, "//button[@aria-label='toggle password visibility']")
        self.error_msg = (By.XPATH, "//p[contains(@class,'error')]")

    # Actions
    def enter_user_id(self, user_id):
        self.driver.find_element(*self.user_id).send_keys(user_id)

    def enter_password(self, password):
        self.driver.find_element(*self.password).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.login_button).click()

    def is_login_button_enabled(self):
        return self.driver.find_element(*self.login_button).is_enabled()

    def toggle_password_visibility(self):
        self.driver.find_element(*self.eye_icon).click()

    def get_error_message(self):
        return self.driver.find_element(*self.error_msg).text
