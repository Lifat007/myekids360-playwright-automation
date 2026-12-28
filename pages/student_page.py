import re

from pages.base_page import BasePage


class StudentPage(BasePage):
    """The child's own dashboard."""

    path = "/student/"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.main = page.locator("main")
        self.heading = page.get_by_role("heading", level=1)
        self.start_lesson = self.main.get_by_role("link", name="Start the lesson")
        self.lesson_links = self.main.get_by_role("link", name="All lessons")
        self.report_links = self.main.get_by_role("link", name="My progress")

    def locked_course_ids(self) -> set[str]:
        """Courses with a progress report but no lessons, because they are not paid for."""
        return self._course_ids(self.report_links) - self._course_ids(self.lesson_links)

    @staticmethod
    def _course_ids(links) -> set[str]:
        hrefs = links.evaluate_all("links => links.map(link => link.getAttribute('href'))")
        return {re.search(r"/learn/(\d+)/", href).group(1) for href in hrefs}


class CreationPage(BasePage):
    path = "/portfolio/new/"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.title = page.get_by_label("Title", exact=True)
        self.submit = page.get_by_role("button", name="Save to private portfolio")
