import re

import pytest
from playwright.sync_api import expect


@pytest.mark.smoke
def test_catalogue_lists_kids_courses(courses):
    for name in ("Coding for Kids", "Python & AI for Kids", "Robotics"):
        expect(courses.course_titles.get_by_text(name, exact=True)).to_be_visible()


@pytest.mark.regression
@pytest.mark.parametrize(
    ("category", "expected"),
    [("coding", "Coding for Kids"), ("python", "Python & AI for Kids"), ("robotics", "Robotics")],
)
def test_filter_by_category(courses, category, expected):
    courses.filter(category=category)
    expect(courses.page).to_have_url(re.compile(f"category={category}"))
    expect(courses.course_titles).to_have_text([expected])


@pytest.mark.regression
@pytest.mark.parametrize(("age", "visible"), [("6", False), ("7", True)])
def test_robotics_age_boundary(courses, age, visible):
    courses.filter(category="robotics", age=age)
    expect(courses.page).to_have_url(re.compile(f"age={age}"))
    if visible:
        expect(courses.course_titles).to_have_text(["Robotics"])
    else:
        expect(courses.empty_state).to_be_visible()


@pytest.mark.regression
@pytest.mark.parametrize(("age", "valid"), [("3", False), ("4", True), ("17", True), ("18", False)])
def test_age_filter_accepts_only_4_to_17(courses, age, valid):
    courses.age.fill(age)
    assert courses.is_valid(courses.age) is valid


@pytest.mark.regression
def test_reset_clears_filters(courses):
    courses.filter(category="robotics")
    expect(courses.course_titles).to_have_count(1)
    courses.reset.click()
    expect(courses.page).to_have_url(re.compile(r"/courses/$"))
    expect(courses.course_titles.get_by_text("Coding for Kids", exact=True)).to_be_visible()


@pytest.mark.smoke
def test_open_course_details(courses):
    courses.open_course("Coding for Kids")
    expect(courses.page).to_have_url(re.compile(r"/courses/coding-for-kids/$"))
    expect(courses.heading).to_have_text("Coding for Kids")


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="MYK-02: intro says three programmes")
def test_intro_matches_number_of_courses(courses):
    expect(courses.course_titles.first).to_be_visible()
    says_three = "three" in courses.intro.inner_text().lower()
    assert not says_three or courses.course_titles.count() == 3
