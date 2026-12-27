import re

import pytest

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
    "/centre/", "/support/", "/privacy-centre/", "/safety/report/", "/admin/",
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
