from playwright.sync_api import expect


class OrderDetailPage:

    def __init__(self, page):
        self.page = page

    def verifyOrderMessage(self):
        self.page.wait_for_selector(".tagline")
        expect(self.page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")
