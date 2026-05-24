from pages.login_page import LoginPage

#login success
def test_success_login(page):
    login = LoginPage(page)
    login.open_url()
    login.login("dhanusriyasugananth@gmail.com", "Dh@nu@028")
    assert login.is_valid_login()

#invalid credentials
def test_invalid_login(page):
    login = LoginPage(page)
    login.open_url()
    login.login("dhanusriyasugananth@gmail.com", "password")
    assert login.is_error_displayed()

#username validation
def test_username(page):
    login = LoginPage(page)
    login.open_url()
    assert login.is_username_visible()

#password validation
def test_password(page):
    login = LoginPage(page)
    login.open_url()
    assert login.is_password_visible()

#login button validation
def test_login_button(page):
    login = LoginPage(page)
    login.open_url()
    login.login("dhanusriyasugananth@gmail.com", "Dh@nu@028")
    login.logout()
    assert "dashboard" in page.url.lower()
