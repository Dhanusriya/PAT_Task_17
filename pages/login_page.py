from utils.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        #Locators
        self.username_input = "input[placeholder='Enter your mail']"
        self.password_input = "input[type='password']"
        self.login_button = "button[type='submit']"
        self.profile_icon = ".profile-click-icon-div"
        self.logout_button = "text='Log out'"
        self.error_message = "//p[contains(text(),'*Incorrect password!')]"

    #Open webpage
    def open_url(self):
        self.page.goto("https://www.zenclass.in/login")
        self.page.wait_for_load_state("networkidle")
        self.page.wait_for_timeout(3000)

    def login(self, username, password):
        try:
            self.enter_text(self.username_input, username)
            self.enter_text(self.password_input, password)

            self.click_element(self.login_button)
        except Exception as e:
            print("Login failed because:", e)

    def is_valid_login(self):
        try:
            self.page.wait_for_url("**dashboard**")
            return True
        except:
            return False

    #logout
    def logout(self):
        try:
            self.click_element(self.profile_icon)
            self.click_element(self.logout_button)
        except Exception as e:
            print("Logout failed because:", e)

    #validate error message
    def is_error_displayed(self):
        try:
            #waits until error message appears
            self.page.locator(self.error_message).wait_for(state="visible", timeout=10000)
            self.page.wait_for_timeout(2000)
            return True
        except Exception as e:
            print("Error message not displayed:", e)
            return False

    def is_username_visible(self):
        return self.is_visible(self.username_input)

    def is_password_visible(self):
        return self.is_visible(self.password_input)

    def is_login_button_visible(self):
        return self.is_visible(self.login_button)