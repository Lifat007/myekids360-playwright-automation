from pages.base_page import BasePage


class TeacherPage(BasePage):
    """Teaching studio with the batches of the signed-in teacher."""

    path = "/teacher/"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.main = page.locator("main")
        self.save_class = page.get_by_role("button", name="Save class")

    def open_batch_tool(self, name: str) -> None:
        """Open a tool of the first batch, such as 'Roster & attendance'."""
        self.main.get_by_role("link", name=name).first.click()
