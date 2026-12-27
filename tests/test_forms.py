import re

import pytest
from playwright.sync_api import expect

from test_data.data import VALID_TRIAL


@pytest.mark.smoke
def test_login_page_loads(login):
    expect(login.username).to_be_visible()
    expect(login.password).to_have_attribute("type", "password")
    expect(login.submit).to_be_enabled()


@pytest.mark.regression
def test_empty_login_is_blocked(login):
    login.submit.click()
    expect(login.page).to_have_url(re.compile(r"/login/$"))
    assert not login.is_valid(login.username)
    assert not login.is_valid(login.password)


@pytest.mark.regression
def test_login_page_links(login):
    expect(login.forgot_password).to_have_attribute("href", "/password-reset/")
    login.create_account.click()
    expect(login.page).to_have_url(re.compile(r"/signup/"))


@pytest.mark.smoke
def test_trial_form_accepts_valid_data(trial):
    """The form is filled and validated but never submitted: it would create a real lead."""
    trial.fill(VALID_TRIAL)
    assert trial.form_is_valid()


@pytest.mark.regression
@pytest.mark.parametrize("field", ["name", "email", "phone", "child_age"])
def test_trial_required_fields(trial, field):
    trial.fill(VALID_TRIAL)
    getattr(trial, field).fill("")
    assert not trial.form_is_valid()


@pytest.mark.regression
def test_trial_requires_consent(trial):
    trial.fill(VALID_TRIAL)
    trial.consent.uncheck()
    assert not trial.form_is_valid()


@pytest.mark.regression
@pytest.mark.parametrize("email", ["plain", "user@", "@example.com", "a b@example.com"])
def test_trial_rejects_invalid_email(trial, email):
    trial.email.fill(email)
    assert not trial.is_valid(trial.email)


@pytest.mark.regression
def test_trial_rejects_negative_age(trial):
    trial.child_age.fill("-1")
    assert not trial.is_valid(trial.child_age)


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="MYK-03: age has no upper limit")
def test_trial_rejects_age_above_17(trial):
    trial.child_age.fill("99")
    assert not trial.is_valid(trial.child_age)


@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="MYK-04: phone accepts letters")
def test_trial_rejects_letters_in_phone(trial):
    trial.phone.fill("abcxyz")
    assert not trial.is_valid(trial.phone)
