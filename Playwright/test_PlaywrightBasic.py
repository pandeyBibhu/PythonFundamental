from playwright.sync_api import Playwright;
from playwright.sync_api import Page,Expect,expect;
import time;

# Playwright fixture syntax: pytest creates and injects the Playwright/Page objects.
# Playwright is the service used to launch browser engines.
def test_PlaywrightBasicc(playwright:Playwright):
    # browser=playwright.chromium.launch()  # Headless: no visible browser window.
    browser=playwright.chromium.launch(headless=False)  # Headed: visible browser window.
    context=browser.new_context()  # Independent browser context (isolated cookies/storage).
    page=context.new_page()  # Opens a new Page; page methods perform navigation and actions.
    page.goto("https://rahulshettyacademy.com/#/index")  # Navigate to a URL.

# The built-in page fixture creates a Page for each test by default.
def test_SecondTest(page:Page):
    page.goto("https://rahulshettyacademy.com/#/index");

def test_Corelocators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
   
    # Locator strategies: get_by_label finds form controls by their label text.
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    # get_by_role uses accessible role/name; select_option chooses a dropdown value.
    page.get_by_role("combobox").select_option("consult")
    # locator("CSS selector") creates a CSS selector locator; check() selects a checkbox.
    page.locator("#terms").check();
    # get_by_role("link", name=...) and get_by_role("button", name=...) locate by role.
    page.get_by_role("link",name="terms")
    page.get_by_role("button",name="Sign In").click()
    # Prefer Playwright auto-waiting assertions instead of time.sleep() in real tests.

def test_loginWithInvalidCredential(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK21")
    page.get_by_role("combobox").select_option("consult")
    # page.get_by_label("terms").check();
    page.locator("#terms").check();
    page.get_by_role("link",name="terms")
    page.get_by_role("button",name="Sign In").click()
    # expect(locator).to_be_visible() waits until the locator is visible.
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible();
