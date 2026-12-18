from playwright.sync_api import expect, Expect, Page, Playwright
from test_Utils.test_APIUtil import ApiUtils
import time


def test_validateOderIdCreatedViaApi(playwright: Playwright):
    api_utils = ApiUtils()
    # API request can create data before the browser UI test begins.
    orderId = api_utils.create_order(playwright)
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_placeholder("email@example.com").fill("bibhupandey763@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("J2k5yrscs@12")
    page.locator("#login").click()
    print("Successfully loggedin")
    page.get_by_role("button", name="ORDERS").click()
    # filter(has_text=...) finds the table row containing the API-created order ID.
    rowheader = page.locator("tr").filter(has_text=orderId)

    rowheader.get_by_role("button", name="View").click()
    time.sleep(3)
    # to_contain_text() waits for the selected text to appear within the locator.
    expect(page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")
