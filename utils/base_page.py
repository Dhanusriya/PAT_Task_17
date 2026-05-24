class BasePage:
    def __init__(self, page):
        self.page = page

    def click_element(self, locator):
        self.page.locator(locator).wait_for(state="visible", timeout=10000)
        self.page.locator(locator).click()

    def enter_text(self, locator, text):
        self.page.locator(locator).wait_for(state="visible", timeout=10000)
        self.page.locator(locator).fill(text)

    def is_visible(self, locator):
        return self.page.locator(locator).is_visible()

    def get_current_url(self):
        return self.page.url