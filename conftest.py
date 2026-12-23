import os
from datetime import datetime

import pytest
from playwright.sync_api import sync_playwright


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach test outcome to the item so fixtures can inspect if a test failed."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


@pytest.fixture(scope="session")
def browser():
    """Launch one Chromium browser for the entire test session."""
    headless = os.environ.get("HEADLESS", "true").lower() == "true"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        yield browser
        browser.close()


@pytest.fixture
def page(browser, request):
    """Give each test a fresh isolated context, and save screenshot + trace on failure."""
    context = browser.new_context(viewport={"width": 1280, "height": 720})
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = context.new_page()
    yield page

    rep_call = getattr(request.node, "rep_call", None)
    if rep_call and rep_call.failed:
        os.makedirs("screenshots", exist_ok=True)
        os.makedirs("traces", exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_name = request.node.name.replace("/", "_").replace("[", "_").replace("]", "")
        page.screenshot(path=f"screenshots/{safe_name}_{stamp}.png", full_page=True)
        context.tracing.stop(path=f"traces/{safe_name}_{stamp}.zip")
    else:
        context.tracing.stop()

    context.close()
