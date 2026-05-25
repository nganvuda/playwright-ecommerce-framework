from playwright.sync_api import Playwright, expect
from Playwright_udemy.utils.apiBase import APIutils

def test_e2e_web_api(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    context.set_default_timeout(60000)
    page = context.new_page()

    #create order
    api_utils = APIutils()
    orderID = api_utils.createOrder(playwright)

    #log in
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_placeholder("email@example.com").fill("1851011@kaplanstudent.edu.au")
    page.get_by_placeholder("enter your passsword").fill("Iamqueen@000")
    page.get_by_role("button", name="Login").click()

    # order history > verify order is presented
    page.get_by_role("button", name="ORDERS").click()
    row = page.locator("tbody tr").filter(has_text=orderID)
    row.get_by_role("button", name="View").click()
    expect(page.get_by_text("Thank you for Shopping With Us")).to_be_visible()
    context.close()
    browser.close()
