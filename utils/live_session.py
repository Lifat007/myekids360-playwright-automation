"""Browser sessions for tests that use a real test account."""

import re

from playwright.sync_api import Browser, Page, expect

from pages.login_page import LoginPage
from utils.config import BASE_URL, DEFAULT_TIMEOUT_MS
from utils.safety import allow_only_sign_in

# One sign-in per account and run: the site allows only 12 attempts in 5 minutes (ACC-03).
_states: dict[str, dict] = {}


def new_page(browser: Browser, state: dict | None = None) -> Page:
    """Open a page that can read everything but can only send login and logout forms."""
    context = browser.new_context(
        storage_state=state, viewport={"width": 1366, "height": 768}, locale="en-US"
    )
    context.set_default_timeout(DEFAULT_TIMEOUT_MS)
    allow_only_sign_in(context)
    return context.new_page()


def sign_in(page: Page, user: str, password: str, home: str) -> None:
    login = LoginPage(page, BASE_URL)
    login.open(f"/login/?next={home}")
    login.username.fill(user)
    login.password.fill(password)
    login.submit.click()
    expect(page).to_have_url(re.compile(f"{home}$"))


def saved_session(browser: Browser, user: str, password: str, home: str) -> dict:
    """Sign in once and return the session, so later pages need no new login."""
    if user not in _states:
        page = new_page(browser)
        sign_in(page, user, password, home)
        _states[user] = page.context.storage_state()
        page.context.close()
    return _states[user]
