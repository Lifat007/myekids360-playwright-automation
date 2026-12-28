"""Read-only checks of the child's own area with a real test account.

Skipped unless MYEKIDS_CHILD_USER and MYEKIDS_CHILD_PASSWORD are set.
Run with: pytest -m live --tracing=off --screenshot=off
"""

import os
import re

import pytest
from playwright.sync_api import expect

from pages.student_page import CreationPage, StudentPage
from utils.config import BASE_URL
from utils.live_session import new_page, saved_session

USER = os.getenv("MYEKIDS_CHILD_USER", "")
PASSWORD = os.getenv("MYEKIDS_CHILD_PASSWORD", "")

# The child profile of the family test account. It belongs to no real child.
TEST_CHILD_ID = 3

pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(not (USER and PASSWORD), reason="no child test account configured"),
]

# Page address and a text that only the right page shows.
STUDENT_PAGES = {
    f"/family-hub/children/{TEST_CHILD_ID}/": "How I like to learn",
    f"/open-credit/learner/{TEST_CHILD_ID}/": "Credit transcript",
    f"/privacy-centre/child/{TEST_CHILD_ID}/": "It is always okay to change your mind",
    "/pathways/": "Create a plan",
    "/schedule/": "Download calendar",
    "/portfolio/": "Add a creation",
    "/studio/creator/": "Project starter",
    "/studio/learning-updates/": "Course experiences",
    "/support/": "Send a new request",
}


@pytest.fixture(scope="module")
def session_state(browser):
    return saved_session(browser, USER, PASSWORD, "/student/")


@pytest.fixture
def student(browser, session_state):
    page = new_page(browser, session_state)
    yield StudentPage(page, BASE_URL)
    page.context.close()


def test_dashboard_greets_the_child(student):
    student.open()
    expect(student.heading).to_contain_text("Hello")
    expect(student.start_lesson).to_be_visible()


def test_dashboard_link_leads_to_child_dashboard(student):
    student.open("/family/")
    expect(student.page).to_have_url(f"{BASE_URL}/student/")


@pytest.mark.parametrize(("path", "text"), STUDENT_PAGES.items(), ids=STUDENT_PAGES.keys())
def test_student_page_opens(student, path, text):
    response = student.open(path)
    assert response.status == 200
    expect(student.page).to_have_url(f"{BASE_URL}{path}")
    expect(student.main).to_contain_text(text)


def test_lesson_opens_with_an_unanswered_quiz(student):
    """The quiz is never submitted: that would change the learner's progress."""
    student.open()
    student.start_lesson.click()
    expect(student.page).to_have_url(re.compile(r"/learn/\d+/lesson/\d+/$"))
    expect(student.main.get_by_role("button", name="Check my understanding")).to_be_visible()
    expect(student.main.get_by_role("radio", checked=True)).to_have_count(0)


def test_unpaid_course_cannot_be_opened(student):
    student.open()
    locked = student.locked_course_ids()
    if not locked:
        pytest.skip("the account has no unpaid course")
    for course_id in locked:
        assert student.open(f"/learn/{course_id}/").status == 403


@pytest.mark.parametrize(
    "path",
    [
        "/family/children/add/",
        "/family-hub/",
        "/teacher/",
        "/family-hub/review/",
        "/privacy-centre/review/",
        "/studio/console/",
    ],
)
def test_child_cannot_open_other_workspaces(student, path):
    assert student.open(path).status == 403


@pytest.mark.parametrize("action", ["edit", "consent"])
def test_child_cannot_open_guardian_forms(student, action):
    assert student.open(f"/family/children/{TEST_CHILD_ID}/{action}/").status == 404


@pytest.mark.parametrize("path", ["/family-hub/children/999999/", "/learn/999999/"])
def test_unknown_record_returns_404(student, path):
    assert student.open(path).status == 404


def test_admin_needs_its_own_login(student):
    student.open("/admin/")
    expect(student.page).to_have_url(re.compile(r"/admin/login/"))


def test_creation_needs_a_title(student):
    """The form is never submitted: that would add a creation to the portfolio."""
    form = CreationPage(student.page, BASE_URL)
    form.open()
    expect(form.submit).to_be_visible()
    assert not form.is_valid(form.title)


def test_every_dashboard_link_opens(student):
    student.open()
    links = student.main.locator("a[href^='/']")
    paths = set(links.evaluate_all("all => all.map(a => a.getAttribute('href').split('#')[0])"))
    assert paths
    status = {path: student.get(path).status for path in sorted(paths)}
    assert {path: code for path, code in status.items() if code >= 400} == {}


def test_child_sees_all_six_choices(student):
    student.open(f"/privacy-centre/child/{TEST_CHILD_ID}/")
    for purpose in (
        "Learning participation",
        "Optional activities",
        "Photo and video capture",
        "Public sharing",
        "Optional data use",
        "Optional research",
    ):
        expect(student.main.get_by_text(purpose, exact=True).first).to_be_visible()


def test_calendar_file(student):
    response = student.get("/schedule/calendar.ics")
    assert response.status == 200
    assert response.text().startswith("BEGIN:VCALENDAR")


def test_certificate_downloads_as_pdf(student):
    student.open(f"/open-credit/learner/{TEST_CHILD_ID}/")
    student.main.get_by_role("link", name="Certificate ↗").first.click()
    expect(student.page).to_have_url(re.compile(r"/certificates/\w+/$"))
    link = student.main.get_by_role("link", name="Download PDF").get_attribute("href")
    response = student.get(link)
    assert response.headers["content-type"] == "application/pdf"
    assert re.search(r"MyeKids360-.+\.pdf", response.headers["content-disposition"])
    assert response.body().startswith(b"%PDF")


@pytest.mark.parametrize("name", ["Download my family records", "Request correction or deletion"])
def test_guardian_actions_are_closed_to_the_child(student, name):
    student.open("/family/profile/")
    link = student.main.get_by_role("link", name=name).first.get_attribute("href")
    assert student.get(link).status in (403, 404)


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="MYK-08: active course is missing")
def test_dashboard_shows_every_active_course(student):
    student.open(f"/family-hub/children/{TEST_CHILD_ID}/")
    expect(student.main).to_contain_text("Learning journey")
    active = re.findall(r"(\S.*· Level \d+)\s+Active", student.main.inner_text())
    if not active:
        pytest.skip("the account has no active course")
    student.open()
    expect(student.start_lesson).to_be_visible()
    shown = student.main.get_by_role("heading").all_inner_texts()
    assert [course for course in active if course not in shown] == []


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="MYK-13: internal text in lessons")
def test_lesson_has_no_internal_planning_text(student):
    student.open()
    student.start_lesson.click()
    expect(student.page).to_have_url(re.compile("/lesson/"))
    expect(student.main).to_contain_text("Goal:")
    assert "proposed teacher-led plan" not in student.main.inner_text().lower()
