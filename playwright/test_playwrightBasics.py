import os

import pytest
from playwright.sync_api import Page


# If I need custom settings (Firefox instead of Chromium, or headless mode), I can launch the browser myself.
def test_playwrightBasics(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://admin.zesty-go.com/")


# With the default settings I can use the built-in page fixture, without creating a browser and context.
def test_playwrightShortCut(page: Page):
    page.goto("https://admin.zesty-go.com/")


# Login details come from environment variables, so they are never saved in the code.
def test_coreLocators(page: Page):
    email = os.environ.get("ZESTYGO_EMAIL")
    password = os.environ.get("ZESTYGO_PASSWORD")
    otp_code = os.environ.get("ZESTYGO_OTP")
    if not (email and password and otp_code):
        pytest.skip("Set ZESTYGO_EMAIL, ZESTYGO_PASSWORD and ZESTYGO_OTP to run this test")

    page.goto("https://admin.zesty-go.com/")
    page.get_by_placeholder("Enter your email").fill(email)
    page.get_by_placeholder("Enter your password").fill(password)
    page.get_by_role("button", name="Sign Me In").click()

    # Find all 6 input boxes using their CSS classes
    otp_boxes = page.locator("input.form-control.text-center.fs-4.fw-bold")

    # Loop through each digit and put it in the corresponding box
    for i, digit in enumerate(otp_code):
        otp_boxes.nth(i).fill(digit)
