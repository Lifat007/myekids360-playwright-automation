"""Stops the suite from creating real data on the live site."""

import re

from playwright.sync_api import BrowserContext, Route

# Submitting any of these creates a lead or an account, or sends an email.
WRITE_ENDPOINTS = re.compile(r"/(trial|contact/request|signup|password-reset)/?(\?.*)?$")


def block_real_submissions(context: BrowserContext) -> None:
    """Abort real POSTs to the endpoints above."""

    def handler(route: Route) -> None:
        if route.request.method == "POST":
            route.abort("blockedbyclient")
        else:
            route.fallback()

    context.route(WRITE_ENDPOINTS, handler)


def allow_only_sign_in(context: BrowserContext) -> None:
    """Stricter guard for a real account: only login and logout may send data."""

    def handler(route: Route) -> None:
        request = route.request
        if request.method in ("GET", "HEAD") or re.search(r"/(login|logout)/", request.url):
            route.fallback()
        else:
            route.abort("blockedbyclient")

    context.route("**/*", handler)
