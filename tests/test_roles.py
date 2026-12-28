"""Access rules that apply to every role, checked read-only with real test accounts.

A role is skipped unless its login is set, see the README.
Run with: pytest -m live --tracing=off --screenshot=off
"""

import os

import pytest
from playwright.sync_api import expect

from pages.family_page import FamilyPage
from utils.config import BASE_URL
from utils.live_session import new_page, saved_session

pytestmark = pytest.mark.live

# Role: prefix of its login settings and its home page.
ROLES = {
    "guardian": ("MYEKIDS", "/family/"),
    "child": ("MYEKIDS_CHILD", "/student/"),
    "teacher": ("MYEKIDS_TEACHER", "/teacher/"),
    "staff": ("MYEKIDS_STAFF", "/centre/"),
    "support": ("MYEKIDS_SUPPORT", "/identity/workspace/"),
}
ADMIN_PAGES = ["/control/", "/studio/incidents/"]

every_role = pytest.mark.parametrize("workspace", ROLES, indirect=True)
families = pytest.mark.parametrize("workspace", ["guardian", "child"], indirect=True)


@pytest.fixture
def workspace(request, browser):
    prefix, home = ROLES[request.param]
    user = os.getenv(f"{prefix}_USER", "")
    password = os.getenv(f"{prefix}_PASSWORD", "")
    if not (user and password):
        pytest.skip(f"no {request.param} test account configured")
    page = new_page(browser, saved_session(browser, user, password, home))
    workspace = FamilyPage(page, BASE_URL)
    workspace.path = home
    yield workspace
    page.context.close()


@every_role
def test_every_sidebar_link_opens(workspace):
    workspace.open()
    links = workspace.menu.get_by_role("link", include_hidden=True)
    paths = set(links.evaluate_all("all => all.map(a => a.getAttribute('href'))"))
    assert paths, "the sidebar has no links"
    status = {path: workspace.get(path).status for path in sorted(paths)}
    assert {path: code for path, code in status.items() if code >= 400} == {}


@every_role
@pytest.mark.parametrize("path", ADMIN_PAGES)
def test_admin_page_is_refused(workspace, path):
    assert workspace.open(path).status == 403


@families
def test_family_cannot_open_staff_figures(workspace):
    assert workspace.open("/studio/kpi/").status == 403


@families
def test_family_is_sent_from_staff_queue_to_own_support_page(workspace):
    workspace.open("/studio/support/")
    expect(workspace.page).to_have_url(f"{BASE_URL}/support/")


@pytest.mark.parametrize("workspace", ["guardian"], indirect=True)
def test_guardian_is_sent_from_child_dashboard_to_own_dashboard(workspace):
    workspace.open("/student/")
    expect(workspace.page).to_have_url(f"{BASE_URL}/family/")


@every_role
def test_session_cookie_is_protected(workspace):
    cookie = next(c for c in workspace.page.context.cookies() if c["name"] == "sessionid")
    assert cookie["secure"]
    assert cookie["httpOnly"]


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="MYK-14: roles page is open to all")
@pytest.mark.parametrize("workspace", ["child"], indirect=True)
def test_roles_page_is_for_administrators_only(workspace):
    assert workspace.open("/identity/roles/").status == 403
