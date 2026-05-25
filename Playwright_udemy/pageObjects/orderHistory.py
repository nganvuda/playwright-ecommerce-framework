from playwright.sync_api import Page
from .orderDetails import OrderDetailPage


class OrderHistoryPage:

    def __init__(self, page: Page):
        self.page = page

    def selectOrder(self, orderID):
        row = self.page.locator("tbody tr").filter(has_text=orderID)
        row.get_by_role("button", name="View").click()
        orderDetailsPage = OrderDetailPage(self.page)
        return orderDetailsPage