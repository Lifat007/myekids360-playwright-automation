from pages.base_page import BasePage


class StaffPage(BasePage):
    """Workspaces of the daycare staff and support roles."""

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.main = page.locator("main")
        self.family_records = self.main.get_by_role("link", name="Open family record")
        self.leads = self.main.locator("a[href^='/identity/leads/']")
