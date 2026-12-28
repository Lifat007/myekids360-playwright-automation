"""Read-only checks of the daycare staff and support roles with real test accounts.

A role is skipped unless its login is set, for example MYEKIDS_STAFF_USER and
MYEKIDS_STAFF_PASSWORD, or MYEKIDS_SUPPORT_USER and MYEKIDS_SUPPORT_PASSWORD.
Run with: pytest -m live --tracing=off --screenshot=off
"""

import os
import re

import pytest
from playwright.sync_api import expect

from pages.staff_page import StaffPage
from utils.config import BASE_URL
from utils.live_session import new_page, saved_session

pytestmark = pytest.mark.live

HOME = {"STAFF": "/centre/", "SUPPORT": "/identity/workspace/"}
PRIVATE_FOR_BOTH = [
    "/teacher/",
    "/family/children/add/",
    "/family-hub/review/",
    "/privacy-centre/review/",
    "/studio/console/",
]
both_roles = pytest.mark.parametrize("open_as", ["STAFF", "SUPPORT"], indirect=True)
staff_only = pytest.mark.parametrize("open_as", ["STAFF"], indirect=True)
support_only = pytest.mark.parametrize("open_as", ["SUPPORT"], indirect=True)


@pytest.fixture(scope="module")
def sessions():
    """Sessions by role, so each account signs in only once per run."""
    return {}


@pytest.fixture
def open_as(request, browser, sessions):
    role = request.param
    user = os.getenv(f"MYEKIDS_{role}_USER", "")
    password = os.getenv(f"MYEKIDS_{role}_PASSWORD", "")
    if not (user and password):
        pytest.skip(f"no {role.lower()} test account configured")
    if role not in sessions:
        sessions[role] = saved_session(browser, user, password, HOME[role])
    page = new_page(browser, sessions[role])
    staff = StaffPage(page, BASE_URL)
    staff.path = HOME[role]
    yield staff
    page.context.close()


@both_roles
def test_dashboard_link_leads_to_own_workspace(open_as):
    open_as.open("/family/")
    expect(open_as.page).to_have_url(f"{BASE_URL}{open_as.path}")


@both_roles
@pytest.mark.parametrize("path", PRIVATE_FOR_BOTH)
def test_role_cannot_open_other_workspaces(open_as, path):
    assert open_as.open(path).status == 403


@both_roles
def test_role_needs_its_own_admin_login(open_as):
    open_as.open("/admin/")
    expect(open_as.page).to_have_url(re.compile(r"/admin/login/"))


@staff_only
def test_staff_opens_assigned_family_record(open_as):
    open_as.open()
    open_as.family_records.first.click()
    expect(open_as.page).to_have_url(re.compile(r"/centre/\d+/$"))
    expect(open_as.main).to_contain_text("Attendance & handover")


@staff_only
def test_unknown_family_record_returns_404(open_as):
    assert open_as.open("/centre/999999/").status == 404


@support_only
def test_support_opens_assigned_lead(open_as):
    open_as.open()
    open_as.leads.first.click()
    expect(open_as.page).to_have_url(re.compile(r"/identity/leads/\d+/$"))
    expect(open_as.main).to_contain_text("Next follow up")


@support_only
def test_unknown_lead_returns_404(open_as):
    assert open_as.open("/identity/leads/999999/").status == 404


@support_only
@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="MYK-10: broken character in title")
def test_lead_title_has_no_broken_characters(open_as):
    open_as.open()
    open_as.leads.first.click()
    expect(open_as.main).to_contain_text("Trial enquiry")
    assert "Â" not in open_as.main.inner_text()
