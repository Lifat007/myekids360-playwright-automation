"""Read-only checks of the teaching studio with a real test account.

Skipped unless MYEKIDS_TEACHER_USER and MYEKIDS_TEACHER_PASSWORD are set.
Run with: pytest -m live --tracing=off --screenshot=off
"""

import os
import re

import pytest
from playwright.sync_api import expect

from pages.teacher_page import TeacherPage
from utils.config import BASE_URL
from utils.live_session import new_page, saved_session

USER = os.getenv("MYEKIDS_TEACHER_USER", "")
PASSWORD = os.getenv("MYEKIDS_TEACHER_PASSWORD", "")

# The child profile of the family test account. It belongs to no real child.
TEST_CHILD_ID = 3

pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(not (USER and PASSWORD), reason="no teacher test account configured"),
]


@pytest.fixture(scope="module")
def session_state(browser):
    return saved_session(browser, USER, PASSWORD, "/teacher/")


@pytest.fixture
def teacher(browser, session_state):
    page = new_page(browser, session_state)
    yield TeacherPage(page, BASE_URL)
    page.context.close()


def test_teacher_sees_own_batches(teacher):
    teacher.open()
    expect(teacher.main).to_contain_text("Your batches")


def test_dashboard_link_leads_to_teaching_studio(teacher):
    teacher.open("/family/")
    expect(teacher.page).to_have_url(f"{BASE_URL}/teacher/")


@pytest.mark.parametrize(
    ("tool", "path", "text"),
    [
        ("Roster & attendance", r"/teacher/attendance/\d+/$", "Attendance for"),
        ("Schedule a class", r"/teacher/batch/\d+/schedule/$", "Number of weekly classes"),
        ("Grades & certificates", r"/open-credit/teacher/batch/\d+/$", "Check each grade"),
    ],
    ids=["attendance", "schedule", "grades"],
)
def test_batch_tool_opens(teacher, tool, path, text):
    teacher.open()
    teacher.open_batch_tool(tool)
    expect(teacher.page).to_have_url(re.compile(path))
    expect(teacher.main).to_contain_text(text)


def test_empty_class_cannot_be_saved(teacher):
    teacher.open()
    teacher.open_batch_tool("Schedule a class")
    expect(teacher.save_class).to_be_visible()
    assert not teacher.save_class.evaluate("button => button.form.checkValidity()")


def test_unknown_batch_returns_404(teacher):
    assert teacher.open("/teacher/attendance/999999/").status == 404


@pytest.mark.parametrize(
    "path",
    ["/family/children/add/", "/family-hub/review/", "/privacy-centre/review/", "/studio/console/"],
)
def test_teacher_cannot_open_other_workspaces(teacher, path):
    assert teacher.open(path).status == 403


@pytest.mark.parametrize("action", ["edit", "consent"])
def test_teacher_cannot_open_family_pages_of_a_child(teacher, action):
    assert teacher.open(f"/family/children/{TEST_CHILD_ID}/{action}/").status == 404


def test_admin_needs_its_own_login(teacher):
    teacher.open("/admin/")
    expect(teacher.page).to_have_url(re.compile(r"/admin/login/"))
