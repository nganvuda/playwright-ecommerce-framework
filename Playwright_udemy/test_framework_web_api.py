import json
from pathlib import Path

import pytest
from playwright.sync_api import Playwright
from Playwright_udemy.pageObjects.login import LoginPage
from Playwright_udemy.utils.apiBaseFramework import APIutils

#JSON file > Utils > Access into test:
credentials_path = Path(__file__).parent / "data" / "credentials.json"
with credentials_path.open() as f:
    test_data = json.load(f)
    print(test_data)
    user_credentials_list = test_data["user_credentials"]

@pytest.mark.smoke
@pytest.mark.parametrize("user_credentials", user_credentials_list)
def test_e2e_web_api(playwright: Playwright, browserInstance, user_credentials):
    userName = user_credentials["userEmail"]
    password = user_credentials["userPassword"]
    #create order
    api_utils = APIutils()
    orderID = api_utils.createOrder(playwright, user_credentials)
    #log in
    loginPage = LoginPage(browserInstance) #object for login class
    loginPage.navigate()
    dashboardPage = loginPage.login(userName, password)
    #dhasboard page
    dashboardPage.selectOrdersNavLink()
    # order history > verify order is presented
    orderHistoryPage = dashboardPage.selectOrdersNavLink()
    orderDetailsPage = orderHistoryPage.selectOrder(orderID)
    orderDetailsPage.verifyOrderMessage()