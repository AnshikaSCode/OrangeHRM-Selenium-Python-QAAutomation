from pages.login_page import LoginPage
from utils.logger import get_logger

logger = get_logger()


def test_invalid_login(driver):

    logger.info("========== Invalid Login Test Started ==========")

    login = LoginPage(driver)

    login.open()

    login.login("Admin", "WrongPassword")

    assert login.is_error_message_displayed()

    logger.info("Invalid Login Verified")

    logger.info("========== Invalid Login Test Finished ==========")