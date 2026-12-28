import re

import pytest

from utils.config import BASE_URL

PUBLIC_PAGES = [
    "/",
    "/courses/",
    "/login/",
    "/signup/",
    "/trial/",
    "/contact/request/",
    "/teachers/",
    "/pages/about/",
    "/pages/safety/",
    "/pages/privacy/",
    "/pages/terms/",
    "/pages/refund/",
    "/pages/family-guide/",
    "/studio/stories/",
    "/robots.txt",
    "/sitemap.xml",
]
PROTECTED_PAGES = [
    "/family-hub/", "/family/", "/portfolio/", "/schedule/", "/pathways/", "/teacher/",
    "/centre/", "/support/", "/privacy-centre/", "/safety/report/", "/admin/", "/student/",
    "/control/", "/identity/roles/", "/studio/support/", "/studio/incidents/", "/studio/kpi/",
    "/centre/apply/", "/open-credit/parent-track/",
]  # fmt: skip


@pytest.mark.api
@pytest.mark.smoke
@pytest.mark.parametrize("path", PUBLIC_PAGES)
def test_public_page_returns_200(api, path):
    assert api.get(path).status == 200


@pytest.mark.api
@pytest.mark.smoke
@pytest.mark.parametrize("path", PROTECTED_PAGES)
def test_protected_page_redirects_to_login(api, path):
    response = api.get(path)
    assert response.url.endswith(f"/login/?next={path}")


@pytest.mark.api
@pytest.mark.regression
def test_unknown_page_returns_404(api):
    response = api.get("/does-not-exist-qa/")
    assert response.status == 404
    assert "off the map" in response.text()


@pytest.mark.api
@pytest.mark.regression
def test_security_headers(api):
    headers = api.get("/").headers
    assert "default-src" in headers["content-security-policy"]
    assert headers["x-content-type-options"] == "nosniff"
    assert headers["x-frame-options"] == "DENY"
    assert "max-age" in headers["strict-transport-security"]


@pytest.mark.api
@pytest.mark.regression
def test_inline_scripts_are_blocked(api):
    policy = api.get("/").headers["content-security-policy"]
    scripts = re.search(r"script-src ([^;]*)", policy) or re.search(r"default-src ([^;]*)", policy)
    assert "'unsafe-inline'" not in scripts.group(1)


@pytest.mark.api
@pytest.mark.regression
@pytest.mark.skipif(not BASE_URL.startswith("https://"), reason="needs an HTTPS environment")
def test_http_redirects_to_https(api):
    response = api.get(BASE_URL.replace("https://", "http://") + "/", max_redirects=0)
    assert response.status in (301, 302, 307, 308)
    assert response.headers["location"].startswith("https://")


@pytest.mark.api
@pytest.mark.regression
def test_form_without_csrf_token_is_rejected(api):
    assert api.post("/login/", form={"username": "", "password": ""}).status == 403


@pytest.mark.api
@pytest.mark.smoke
def test_health_check(api):
    assert api.get("/health/").json() == {"status": "ok"}


@pytest.mark.api
@pytest.mark.regression
def test_every_course_has_a_syllabus(api):
    paths = set(re.findall(r"/courses/[\w-]+/", api.get("/sitemap.xml").text()))
    assert paths, "no courses in the sitemap"
    status = {path: api.get(f"{path}syllabus/").status for path in sorted(paths)}
    assert {path: code for path, code in status.items() if code != 200} == {}


@pytest.mark.api
@pytest.mark.regression
@pytest.mark.parametrize("path", ["/courses/qa-unknown-course/", "/certificates/QA0000000000/"])
def test_unknown_course_or_certificate_returns_404(api, path):
    assert api.get(path).status == 404


@pytest.mark.api
@pytest.mark.regression
def test_home_page_has_no_broken_internal_links(api):
    hrefs = set(re.findall(r'<a[^>]+href="(/[^"#]*)', api.get("/").text()))
    assert hrefs, "no internal links found"
    broken = {href: status for href in sorted(hrefs) if (status := api.get(href).status) >= 400}
    assert not broken


@pytest.mark.api
@pytest.mark.known_defect
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="MYK-05: same title on many pages")
def test_key_pages_have_their_own_title(api):
    titles = []
    for path in ("/", "/login/", "/signup/", "/trial/"):
        match = re.search(r"<title>(.*?)</title>", api.get(path).text(), re.S)
        titles.append(match.group(1).strip() if match else "")
    assert len(set(titles)) == len(titles)
