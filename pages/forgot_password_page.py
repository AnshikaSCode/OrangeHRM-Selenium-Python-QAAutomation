from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ForgotPasswordPage:

    FORGOT_PASSWORD_LINK = (
        By.XPATH,
        "//p[text()='Forgot your password? ']"
    )

    USERNAME = (
        By.NAME,
        "username"
    )

    RESET_BUTTON = (
        By.XPATH,
        "//button[@type='submit']"
    )

    SUCCESS_MESSAGE = (
        By.XPATH,
        "//h6[text()='Reset Password link sent successfully']"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click_forgot_password(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.FORGOT_PASSWORD_LINK
            )
        ).click()

    def enter_username(self, username):
        self.wait.until(
            EC.visibility_of_element_located(
                self.USERNAME
            )
        ).send_keys(username)

    def click_reset(self):
        self.driver.find_element(
            *self.RESET_BUTTON
        ).click()

    def get_success_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                self.SUCCESS_MESSAGE
            )
        ).text