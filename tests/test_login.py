import pytest

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.excel_reader import get_login_data
from utils.logger import get_logger

logger = get_logger()


@pytest.mark.parametrize(
    "username,password,expected",
    get_login_data()
)
def test_login(driver, username, password, expected):

    logger.info("========== Login Test Started ==========")

    login = LoginPage(driver)

    login.open()

    login.login(username, password)

    if expected == "Pass":

        dashboard = DashboardPage(driver)

        assert dashboard.is_dashboard_displayed()

        logger.info("Login Successful")

    else:

        assert login.is_error_message_displayed()

        logger.info("Login Failed Successfully")

    logger.info("========== Login Test Finished ==========")