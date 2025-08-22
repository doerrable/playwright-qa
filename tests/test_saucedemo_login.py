from playwright.sync_api import Page, expect

URL = "https://www.saucedemo.com/"
USER = "standard_user"
PASS = "secret_sauce"

def test_login_success(page: Page):
    page.goto(URL)
    page.fill("#user-name", USER)
    page.fill("#password", PASS)
    page.click("#login-button")
    expect(page).to_have_url(lambda url: "/inventory.html" in url)

def test_login_failure(page: Page):
    page.goto(URL)
    page.fill("#user-name", "bad_user")
    page.fill("#password", "bad_pass")
    page.click("#login-button")
    expect(page.locator("[data-test='error']")).to_be_visible()
