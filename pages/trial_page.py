from pages.base_page import BasePage


class TrialPage(BasePage):
    path = "/trial/"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.heading = page.get_by_role("heading", level=1)
        self.name = page.locator("#id_name")
        self.email = page.locator("#id_email")
        self.phone = page.locator("#id_phone")
        self.course = page.locator("#id_course")
        self.child_age = page.locator("#id_child_age")
        self.mode = page.locator("#id_mode")
        self.message = page.locator("#id_message")
        self.consent = page.locator("#id_consent")
        self.submit = page.get_by_role("button", name="Request a trial")

    def fill(self, data: dict[str, str]) -> None:
        self.name.fill(data["name"])
        self.email.fill(data["email"])
        self.phone.fill(data["phone"])
        self.course.select_option(label=data["course"])
        self.child_age.fill(data["child_age"])
        self.mode.select_option(data["mode"])
        self.message.fill(data["message"])
        self.consent.check()

    def form_is_valid(self) -> bool:
        return self.name.evaluate("el => el.form.checkValidity()")
