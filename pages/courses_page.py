from pages.base_page import BasePage


class CoursesPage(BasePage):
    path = "/courses/"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.heading = page.get_by_role("heading", level=1)
        self.intro = page.locator(".catalog-intro .page-heading p")
        self.category = page.locator(".filter-bar select[name='category']")
        self.age = page.locator(".filter-bar input[name='age']")
        self.submit = page.get_by_role("button", name="Find a programme")
        self.reset = page.locator(".filter-bar a[href='/courses/']")
        self.course_titles = page.locator("article.programme-card h3")
        self.empty_state = page.get_by_text("No matching programmes yet.")

    def filter(self, category: str = "", age: str = "") -> None:
        self.category.select_option(category)
        self.age.fill(age)
        self.submit.click()

    def open_course(self, name: str) -> None:
        self.course_titles.get_by_role("link", name=name, exact=True).click()
