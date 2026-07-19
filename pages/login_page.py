from selenium.webdriver.common.by import By
from utils.logger import get_logger

logger = get_logger()


class LoginPage:

    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")
    ERROR_MESSAGE = (
        By.XPATH,
        "//p[contains(@class,'oxd-alert-content-text')]"
    )

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        logger.info("Opening OrangeHRM Login Page")
        self.driver.get(
            "https://opensource-demo.orangehrmlive.com"
        )

    def enter_username(self, username):
        logger.info(f"Entering Username : {username}")
        self.driver.find_element(
            *self.USERNAME
        ).clear()
        self.driver.find_element(
            *self.USERNAME
        ).send_keys(username)

    def enter_password(self, password):
        logger.info("Entering Password")
        self.driver.find_element(
            *self.PASSWORD
        ).clear()
        self.driver.find_element(
            *self.PASSWORD
        ).send_keys(password)

    def click_login(self):
        logger.info("Clicking Login Button")
        self.driver.find_element(
            *self.LOGIN_BUTTON
        ).click()

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self):
        logger.info("Reading Error Message")
        return self.driver.find_element(
            *self.ERROR_MESSAGE
        ).text

    def is_error_message_displayed(self):
        logger.info("Invalid Credentials Displayed")
        return self.driver.find_element(
            *self.ERROR_MESSAGE
        ).is_displayed()