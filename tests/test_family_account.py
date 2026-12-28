"""Read-only checks of the family area with a real test account.

Skipped unless MYEKIDS_USER and MYEKIDS_PASSWORD are set.
Run with: pytest -m live --tracing=off --screenshot=off
Traces and screenshots stay off because they can contain the login.
"""

import os
import re

import pytest
from playwright.sync_api import Browser, Page, expect

from pages.family_page import AddLearnerPage, FamilyPage
from pages.login_page import LoginPage
from utils.config import BASE_URL, DEFAULT_TIMEOUT_MS
from utils.safety import allow_only_sign_in

USER = os.getenv("MYEKIDS_USER", "")
PASSWORD = os.getenv("MYEKIDS_PASSWORD", "")

pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(not (USER and PASSWORD), reason="no test account configured"),
]

# Page address and a text that only the right page shows.
FAMILY_PAGES = {
    "/family/profile/": "Download my family records",
    "/family-hub/": "Guardians & permissions",
    "/pathways/": "Create a plan",
    "/schedule/": "Download calendar",
    "/portfolio/": "Add a creation",
    "/open-credit/": "How Open Credit works",
    "/studio/notifications/": "Notification centre",
    "/studio/trials/": "Available trial classes",
    "/privacy-centre/": "Communication choices",
    "/identity/": "Contact verification",
    "/centre/": "School & daycare",
    "/support/": "Send a new request",
}


def new_page(browser: Browser, state: dict | None = None) -> Page:
    context = browser.new_context(
        storage_state=state, viewport={"width": 1366, "height": 768}, locale="en-US"
    )
    context.set_default_timeout(DEFAULT_TIMEOUT_MS)
    allow_only_sign_in(context)
    return context.new_page()


def sign_in(page: Page) -> None:
    login = LoginPage(page, BASE_URL)
    login.open("/login/?next=/family/")
    login.username.fill(USER)
    login.password.fill(PASSWORD)
    login.submit.click()
    expect(page).to_have_url(re.compile(r"/family/$"))


@pytest.fixture(scope="module")
def session_state(browser):
    """Sign in once and reuse the session, so a run needs only two logins."""
    page = new_page(browser)
    sign_in(page)
    state = page.context.storage_state()
    page.context.close()
    return state


@pytest.fixture
def family(browser, session_state):
    page = new_page(browser, session_state)
    yield FamilyPage(page, BASE_URL)
    page.context.close()


def test_dashboard_greets_the_parent(family):
    family.open()
    expect(family.heading).to_contain_text("Hello")
    expect(family.logout_button).to_be_visible()


@pytest.mark.parametrize(("path", "text"), FAMILY_PAGES.items(), ids=FAMILY_PAGES.keys())
def test_family_page_opens(family, path, text):
    response = family.open(path)
    assert response.status == 200
    expect(family.page).to_have_url(f"{BASE_URL}{path}")
    expect(family.main).to_contain_text(text)


@pytest.mark.parametrize(
    ("name", "path"),
    [("Calendar", "/schedule/"), ("Creations", "/portfolio/"), ("My profile", "/family/profile/")],
)
def test_workspace_menu(family, name, path):
    family.open()
    family.open_from_menu(name)
    expect(family.page).to_have_url(f"{BASE_URL}{path}")


def test_parent_cannot_open_teacher_workspace(family):
    response = family.open("/teacher/")
    assert response.status == 403
    expect(family.main).to_contain_text("This space is private.")


def test_unknown_child_returns_404(family):
    assert family.open("/family-hub/children/999999/").status == 404


def test_add_learner_form_needs_name_age_and_consent(family):
    """The form is never submitted: that would create a real child profile."""
    form = AddLearnerPage(family.page, BASE_URL)
    form.open()
    form.submit.click()
    expect(form.page).to_have_url(re.compile(r"/family/children/add/$"))
    for field in (form.alias, form.age, form.consent):
        assert not form.is_valid(field)


def test_add_learner_rejects_negative_age(family):
    form = AddLearnerPage(family.page, BASE_URL)
    form.open()
    form.age.fill("-1")
    assert not form.is_valid(form.age)


def test_logout_ends_the_session(browser):
    page = new_page(browser)
    sign_in(page)
    family = FamilyPage(page, BASE_URL)
    family.logout_button.click()
    expect(family.logout_button).to_be_hidden()
    family.open()
    expect(page).to_have_url(re.compile(r"/login/\?next=/family/"))
    page.context.close()


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="MYK-06: sandbox checkout is public")
def test_order_page_does_not_mention_sandbox(family):
    family.open()
    if not family.pending_courses.count():
        pytest.skip("the account has no pending order")
    family.pending_courses.first.click()
    expect(family.page).to_have_url(re.compile("/payments/orders/"))
    expect(family.main).to_be_visible()
    assert "sandbox" not in family.main.inner_text().lower()


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="MYK-07: unpaid courses are counted")
def test_learning_now_counts_only_open_courses(family):
    family.open()
    if not family.pending_courses.count():
        pytest.skip("the account has no pending order")
    shown = int(re.search(r"\d+", family.learning_now.inner_text()).group())
    assert shown == family.open_courses.count()
