import pytest

from pages.courses_page import CoursesPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.trial_page import TrialPage
from utils.config import BASE_URL


@pytest.fixture
def home(page):
    home_page = HomePage(page, BASE_URL)
    home_page.open()
    return home_page


@pytest.fixture
def courses(page):
    courses_page = CoursesPage(page, BASE_URL)
    courses_page.open()
    return courses_page


@pytest.fixture
def login(page):
    login_page = LoginPage(page, BASE_URL)
    login_page.open()
    return login_page


@pytest.fixture
def trial(page):
    trial_page = TrialPage(page, BASE_URL)
    trial_page.open()
    return trial_page


@pytest.fixture(scope="session")
def api(playwright):
    context = playwright.request.new_context(base_url=BASE_URL)
    yield context
    context.dispose()
