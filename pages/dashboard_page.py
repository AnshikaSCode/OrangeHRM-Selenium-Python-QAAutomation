from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DashboardPage:

    DASHBOARD_HEADER = (
        By.XPATH,
        "//h6[text()='Dashboard']"
    )

    PROFILE_DROPDOWN = (
        By.XPATH,
        "//span[@class='oxd-userdropdown-tab']"
    )

    LOGOUT_BUTTON = (
        By.XPATH,
        "//a[text()='Logout']"
    )

    def __init__(self, driver):
        self.driver = driver

    def is_dashboard_displayed(self):
        return self.driver.find_element(
            *self.DASHBOARD_HEADER
        ).is_displayed()

    def logout(self):
        wait = WebDriverWait(self.driver, 10)

        wait.until(
            EC.element_to_be_clickable(self.PROFILE_DROPDOWN)
        ).click()

        wait.until(
            EC.element_to_be_clickable(self.LOGOUT_BUTTON)
        ).click()