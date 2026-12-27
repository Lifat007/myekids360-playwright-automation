from pages.base_page import BasePage


class LoginPage(BasePage):
    path = "/login/"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.heading = page.get_by_role("heading", level=1)
        self.username = page.locator("#id_username")
        self.password = page.locator("#id_password")
        self.submit = page.get_by_role("button", name="Continue to my workspace")
        self.forgot_password = page.get_by_role("link", name="Forgot your password?")
        self.create_account = page.get_by_role("link", name="Create a family account")
