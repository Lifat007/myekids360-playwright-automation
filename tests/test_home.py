import re

import pytest
from playwright.sync_api import expect

from test_data.data import KIDS_COURSES, PARENT_COURSES


@pytest.mark.smoke
def test_home_page_loads(home):
    expect(home.page).to_have_title(re.compile("MyeKids"))
    expect(home.heading).to_contain_text("Little minds.")
    expect(home.html).to_have_attribute("lang", "en")


@pytest.mark.smoke
def test_book_a_trial_opens_trial_form(home):
    home.book_trial.click()
    expect(home.page).to_have_url(re.compile(r"/trial/$"))


@pytest.mark.regression
@pytest.mark.parametrize(
    ("link", "url"), [("Programmes", r"/courses/$"), ("For parents", r"/pages/safety/$")]
)
def test_main_navigation(home, link, url):
    home.main_nav.get_by_role("link", name=link).click()
    expect(home.page).to_have_url(re.compile(url))


@pytest.mark.regression
@pytest.mark.parametrize("age", ["4", "6", "7", "17"], ids=lambda a: f"age-{a}")
def test_age_selector_respects_minimum_age(home, age):
    """Boundary values around the minimum ages 4 and 7."""
    home.select_age(age)
    for course, minimum_age in KIDS_COURSES.items():
        card = home.roadmap_titles.get_by_text(course, exact=True)
        expect(card).to_have_count(1 if int(age) >= minimum_age else 0)


@pytest.mark.regression
@pytest.mark.parametrize(("steps", "message"), [(1, "Almost!"), (3, "You did it!"), (4, "Almost!")])
def test_robot_challenge_feedback(home, steps, message):
    home.close_welcome()
    home.answer_challenge(steps)
    expect(home.challenge_feedback).to_contain_text(message)


@pytest.mark.regression
def test_feature_filter_has_one_active_option(home):
    home.close_welcome()
    home.filter_features("teaching")
    active = home.page.locator("[data-feature-filter][aria-pressed='true']")
    expect(active).to_have_count(1)
    expect(active).to_have_text("For teachers & mentors")


@pytest.mark.regression
def test_welcome_card_can_be_dismissed(home):
    expect(home.welcome).to_be_visible()
    home.close_welcome()
    expect(home.welcome).to_be_hidden()


@pytest.mark.regression
def test_site_guide_answers_fee_question(home):
    home.open_guide()
    expect(home.guide_panel).to_be_visible()
    expect(home.guide_launcher).to_have_attribute("aria-expanded", "true")
    home.ask_about_fees()
    expect(home.guide_messages.last).to_contain_text("Coding for Kids")
    expect(home.guide_messages.last).to_contain_text("BDT")
    home.close_guide.click()
    expect(home.guide_panel).to_be_hidden()


@pytest.mark.smoke
def test_switch_to_bangla_and_back(home):
    home.switch_language()
    expect(home.html).to_have_attribute("lang", "bn")
    expect(home.main_nav).to_contain_text("কোর্সসমূহ")
    home.switch_language()
    expect(home.html).to_have_attribute("lang", "en")
    expect(home.main_nav).to_contain_text("Programmes")


@pytest.mark.regression
def test_language_choice_is_remembered(home):
    home.switch_language()
    expect(home.html).to_have_attribute("lang", "bn")
    home.open("/courses/")
    expect(home.html).to_have_attribute("lang", "bn")


@pytest.mark.regression
@pytest.mark.parametrize("width", [360, 390])
@pytest.mark.parametrize("path", ["/", "/courses/", "/login/", "/signup/", "/trial/"])
def test_no_horizontal_scroll_on_a_phone(home, path, width):
    home.page.set_viewport_size({"width": width, "height": 800})
    home.open(path)
    content = home.page.evaluate("document.documentElement.scrollWidth")
    assert content <= width


@pytest.mark.accessibility
@pytest.mark.parametrize("path", ["/login/", "/signup/", "/trial/", "/contact/request/"])
def test_every_form_field_has_a_label(home, path):
    home.open(path)
    fields = home.page.locator("main").locator("input:visible, select:visible, textarea:visible")
    expect(fields.first).to_be_visible()
    unlabelled = fields.evaluate_all(
        "all => all.filter(el => !el.labels.length && !el.ariaLabel).map(el => el.name)"
    )
    assert unlabelled == []


@pytest.mark.regression
def test_mobile_menu_opens_and_closes(home):
    home.page.set_viewport_size({"width": 390, "height": 844})
    expect(home.menu_toggle).to_have_attribute("aria-expanded", "false")
    home.menu_toggle.click()
    expect(home.menu_toggle).to_have_attribute("aria-expanded", "true")
    expect(home.main_nav.get_by_role("link", name="Programmes")).to_be_visible()
    home.menu_toggle.click()
    expect(home.menu_toggle).to_have_attribute("aria-expanded", "false")


@pytest.mark.accessibility
def test_every_image_has_alt_attribute(home):
    expect(home.page.locator("img:not([alt])")).to_have_count(0)


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="MYK-01: parent courses suggested")
def test_parent_courses_are_not_suggested_to_a_young_child(home):
    home.select_age("4")
    expect(home.roadmap_titles.get_by_text("Coding for Kids", exact=True)).to_be_visible()
    shown = home.roadmap_titles.all_inner_texts()
    assert not set(shown) & set(PARENT_COURSES)
