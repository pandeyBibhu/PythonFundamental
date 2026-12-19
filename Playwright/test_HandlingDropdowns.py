import time
from operator import and_

from playwright.sync_api import Playwright,Page,Expect,expect;

def browserLaunch(playwright:Playwright):
    browser_context=playwright.chromium.launch(headless=False)
    newcontext=browser_context.new_context()
    page=newcontext.new_page()
def test_login(page:Page):
    page.goto("http://127.0.0.1:8788/login")
    page.get_by_label("Username").fill("admin")
    page.get_by_placeholder("Enter password").fill("Admin@123")
    page.get_by_role("checkbox", name="remember").set_checked(True)
    page.get_by_role("button", name="Login").click()
def logout(page:Page):
    logoutButton=page.get_by_role("button",name="Logout")
    logoutButton.focus()
    logoutButton.click()
def test_globalSearch(page):
    searchModule = page.get_by_label("Search modules")
    searchModule.focus()
    searchModule.clear()
    searchModule.fill("Basic Web Elements")
    page.keyboard.press("Enter")
def test_ValidateDropDownHeader(page:Page):
    page.get_by_role("link",name="Dropdowns").click()
    headerText=page.locator("#dropdowns-title").filter(has_text="Dropdowns").inner_text()
    print("\nHeader Text::\n",headerText)
    expect(page.locator("#dropdowns-title")).to_have_text(headerText)
def test_validateSingleSelectDropDown(page:Page):
    expected_options = [
        "Cricket",
        "Football",
        "Tennis",
        "Hockey",
        "Badminton"
    ]
    test_login(page)
    test_globalSearch(page)
    test_ValidateDropDownHeader(page)
    print(page.get_by_role("heading",name="Single-select dropdown").inner_text())
    expect(page.get_by_role("heading",name="Single-select dropdown")).to_have_text("Single-select dropdown")
    allOption=page.locator("select[name='sport'] option").all_text_contents();
    print(allOption,"\n")
    #Validating the all option count and Availabe option text in the dropdown
    expect(page.locator("select[name='sport'] option")).to_have_count(5)
    expect(page.locator("select[name='sport'] option")).to_have_text(expected_options);
    dropdown=page.locator("select[name='sport']");
    #Validating each options using for loop
    for index,option in enumerate(allOption):
        if option in expected_options:
            print(index,"=",option);

    #Selecting each option using for loop
    for index,option in enumerate(allOption):
        if option in expected_options:
            dropdown.select_option(option)
            print("selected at ",index," ",option)
            # time.sleep(5)
    time.sleep(2)
    # Select the required option
    dropdown.select_option(label="Tennis")

    # Verify final selected option
    expect(dropdown).to_have_value("Tennis")

    logout(page);
def test_validateNonNativeDropdownOrCustomDropdown(page:Page):
    expected_options=["Chrome","Firefox","Edge","Safari"]
    test_login(page);
    test_globalSearch(page)
    test_ValidateDropDownHeader(page)
    print("Dorpdown Name::",page.get_by_role("heading",name="Custom dropdown").inner_text())
    expect(page.get_by_role("heading",name="Custom dropdown"))

    print("Initial display text of dropdown::",page.locator("#browsers-trigger span").inner_text())
    print("Identifying and trying to click on the dropdown");
    page.locator("#browsers-trigger").click()
    time.sleep(10)
    print("\nClicked on the dropdown\n")
    allDropdowntext=page.locator(".dropdown #browsers").get_by_role("button").all_text_contents()
    print("Dropdown options are::",allDropdowntext)

    expect(page.locator(".dropdown #browsers").get_by_role("button")).to_have_count(4)
    expect(page.locator(".dropdown #browsers").get_by_role("button")).to_have_text(expected_options)
    print("All dropdown values are verified and matching\n")
    print("Select one dropdown value")
    allDropdown=page.locator(".dropdown #browsers")
    print("Verify the selected option")
    allDropdown.get_by_role("button",name="Chrome",exact=True).click()
    time.sleep(10)
    expect(page.locator("#browsers-trigger span")).to_have_text("Chrome")
    print("Selected browser option is ::",page.locator("#browsers-trigger span").inner_text())








