from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.logger import get_logger

logger = get_logger()


def test_logout(driver):

    logger.info("========== Logout Test Started ==========")

    login = LoginPage(driver)

    login.open()

    login.login("Admin", "admin123")

    dashboard = DashboardPage(driver)

    dashboard.logout()

    logger.info("Logout Successful")

    logger.info("========== Logout Test Finished ==========")