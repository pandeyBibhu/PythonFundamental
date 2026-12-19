from playwright.sync_api import Playwright,Page,Expect,expect
import time
def test_browserContext(playwright):
    browser_context=playwright.chromium.launch(headless=False)
    context=browser_context.new_context(no_viewport=True);
    page=context.new_page();
    page.goto("http://127.0.0.1:8788/login")

def test_LoginWithValidCredential(page:Page):
    page.goto("http://127.0.0.1:8788/login")
    page.get_by_label("Username").fill("admin")
    page.get_by_placeholder("Enter password").fill("Admin@123")
    page.get_by_role("checkbox",name="remember").set_checked(True)
    page.get_by_role("button",name="Login").click()
    time.sleep(3)
    homePageText=page.locator("div.hero h1").inner_text()
    print(homePageText)
    expect(page.locator("div.hero h1")).to_have_text("Welcome, admin")

    logout=page.get_by_role("button",name="Logout")
    logout.focus()
    logout.click()
    loggedoutResult=page.locator("#login-result").inner_text()
    print(loggedoutResult)
    expect(page.locator("#login-result")).to_have_text("Logged out successfully.")
    time.sleep(10)
def test_BasicWebElements(page:Page):
        page.goto("http://127.0.0.1:8788/login")
        page.get_by_label("Username").fill("admin")
        page.get_by_placeholder("Enter password").fill("Admin@123")
        page.get_by_role("checkbox", name="remember").set_checked(True)
        page.get_by_role("button", name="Login").click()
        searchModule=page.get_by_label("Search modules")
        searchModule.focus()
        searchModule.clear()
        searchModule.fill("Basic Web Elements")
        page.keyboard.press("Enter")
        print(page.get_by_role("heading",name="Basic Web Elements").inner_text())
        expect(page.get_by_role("heading",name="Basic Web Elements")).to_have_text("Basic Web Elements")

        print("Validating profile validation")
        print(page.get_by_role("heading",name="Profile validation").inner_text())
        expect(page.get_by_role("heading",name="Profile validation")).to_have_text("Profile validation")

        page.get_by_placeholder("Letters and spaces").fill("Test Demo")
        page.get_by_label("Demo password").fill("Demo@password")
        page.get_by_label("Email").fill("Demo@testmail.com")
        page.get_by_label("Age").fill("25")
        time.sleep(10)
        page.get_by_label("Telephone").fill("1234567890")
        page.get_by_label("Website").fill("demo.website.com")
        page.get_by_label("Bio").fill("I am Super duper Dancer")
        page.get_by_role("button",name="Submit").click()
        time.sleep(5)


