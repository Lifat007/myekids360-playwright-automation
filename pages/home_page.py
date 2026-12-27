from pages.base_page import BasePage


class HomePage(BasePage):
    path = "/"

    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.html = page.locator("html")
        self.heading = page.get_by_role("heading", level=1)
        self.main_nav = page.locator("#main-nav")
        self.menu_toggle = page.locator(".menu-toggle")
        self.book_trial = page.locator("header .nav-actions a[href='/trial/']")
        self.language_button = page.locator(".language-form button")

        self.age_select = page.get_by_label("How old is your learner?")
        self.roadmap_titles = page.locator(".roadmap-cards article:visible h3")

        self.challenge_feedback = page.locator("#challenge-feedback")
        self.feature_filters = page.locator("[data-feature-filter]")

        self.welcome = page.locator(".guide-welcome")
        self.dismiss_welcome = page.get_by_role("button", name="Dismiss welcome")
        self.guide_launcher = page.locator(".guide-launcher")
        self.guide_panel = page.locator("#guide-panel")
        self.guide_messages = page.locator(".guide-messages .guide-message")
        self.close_guide = page.get_by_role("button", name="Close guide")

    def select_age(self, age: str) -> None:
        self.age_select.select_option(age)

    def answer_challenge(self, steps: int) -> None:
        self.page.locator(f"#little-challenge [data-steps='{steps}']").click()

    def filter_features(self, audience: str) -> None:
        self.page.locator(f"[data-feature-filter='{audience}']").click()

    def close_welcome(self) -> None:
        """The welcome card can cover other controls, so tests dismiss it first."""
        self.dismiss_welcome.click()

    def open_guide(self) -> None:
        self.close_welcome()
        self.guide_launcher.click()

    def ask_about_fees(self) -> None:
        self.guide_panel.get_by_role("button", name="Courses & fees").click()

    def switch_language(self) -> None:
        self.language_button.click()
