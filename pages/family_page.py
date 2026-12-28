import re

from pages.base_page import BasePage


class FamilyPage(BasePage):
    """Parent dashboard and the workspace menu."""

    path = "/family/"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.main = page.locator("main")
        self.heading = page.get_by_role("heading", level=1)
        self.menu = page.get_by_role("complementary", name="Workspace menu")
        self.logout_button = page.locator("header").get_by_role("button", name="Logout")
        self.learning_now = self.main.get_by_role("link", name="Learning now").first
        self.open_courses = self.main.get_by_role("link", name=re.compile("^Continue"))
        self.pending_courses = self.main.get_by_role("link", name="Pending payment")

    def open_from_menu(self, name: str) -> None:
        self.menu.get_by_role("link", name=name).click()


class AddLearnerPage(BasePage):
    path = "/family/children/add/"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.alias = page.get_by_label("Alias")
        self.age = page.get_by_label("Age", exact=True)
        self.consent = page.get_by_label(re.compile("responsible guardian"))
        self.submit = page.get_by_role("button", name="Add learner")
