from pages.login_page import LoginPage
import pytest

@pytest.mark.parametrize(
        'login, passw',
        [
            pytest.param('standard_user', 'secret_sauce', id='standard_user'),
            pytest.param('problem_user', 'secret_sauce', id='problem_user'),
            pytest.param('performance_glitch_user', 'secret_sauce', id='performance_glitch_user'),
            pytest.param('error_user', 'secret_sauce', id='error_user'),
            pytest.param('visual_user', 'secret_sauce', id='visual_user'),
        ]
)

def test_login_valid(login, passw, driver):
    login_page = LoginPage(driver)
    login_page.open('https://www.saucedemo.com/')
    login_page.enter_login(login)
    login_page.enter_password(passw)
    login_page.click_login()
    assert "inventory" in login_page.get_current_url()

@pytest.mark.parametrize(
        'login, passw, expected_error',
        [
            pytest.param('locked_out_user', 'secret_sauce', 'Epic sadface: Sorry, this user has been locked out', id='locked_out_user'),
            pytest.param(' ', ' ', 'Epic sadface: Username and password do not match any user in this service', id='spaces_instead_of_creds'),
            pytest.param('', '', 'Epic sadface: Username is required', id='empty_fields'),
        ]
)

def test_login_invalid(login, passw, expected_error, driver):
    login_page = LoginPage(driver)
    login_page.open('https://www.saucedemo.com/')
    login_page.enter_login(login)
    login_page.enter_password(passw)
    login_page.click_login()
    assert expected_error in login_page.get_error_text()



