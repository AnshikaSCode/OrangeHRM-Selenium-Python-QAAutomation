import pytest
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage


@pytest.mark.skip(
    reason="OrangeHRM demo Forgot Password flow is not functioning consistently on the public demo site."
)
def test_forgot_password(driver):

    login = LoginPage(driver)
    forgot = ForgotPasswordPage(driver)

    login.open()

    forgot.click_forgot_password()

    forgot.enter_username("Admin")

    forgot.click_reset()

    assert (
        forgot.get_success_message()
        == "Reset Password link sent successfully"
    )