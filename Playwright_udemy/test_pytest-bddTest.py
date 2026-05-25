import pytest
from pytest_bdd import given, when, then, parsers, scenarios

from Playwright_udemy.pageObjects.login import LoginPage
from Playwright_udemy.utils.apiBaseFramework import APIutils

scenarios('features/orderTransaction.feature')

@pytest.fixture
def shared_data():
    return {}

@given(parsers.parse("Place the item order with {username} and {password}"))
def place_order(playwright, username, password, shared_data):
    user_credentials = {}
    user_credentials['userEmail'] = username
    user_credentials['userPassword'] = password
    api_utils = APIutils()
    orderID = api_utils.createOrder(playwright, user_credentials)
    shared_data['order_id'] = orderID

@given("The user is on landing page")
def user_is_on_landing_page(browserInstance, shared_data):
    loginPage = LoginPage(browserInstance) #object for login class
    loginPage.navigate()
    shared_data['login_page'] = loginPage

@when(parsers.parse("I log into portal with {username} and {password}"))
def log_into_portal( username, password, shared_data):
    loginPage = shared_data['login_page']
    dashboardPage = loginPage.login(username, password)
    shared_data['dashboard_page'] = dashboardPage

@when("I navigate to order page")
def navigate_to_orders_page(shared_data):
    dashboardPage = shared_data['dashboard_page']
    orderHistoryPage = dashboardPage.selectOrdersNavLink()
    shared_data['orderHistory_page'] = orderHistoryPage


@when("Select the orderID")
def select_orderID(shared_data):
    orderHistoryPage = shared_data['orderHistory_page']
    orderID = shared_data['order_id']
    orderDetailsPage = orderHistoryPage.selectOrder(orderID)
    shared_data['orderDetails_page'] = orderDetailsPage


@then("Order message is successfully displayed")
def order_message_displayed(shared_data):
    ordersDetailsPage = shared_data['orderDetails_page']
    ordersDetailsPage.verifyOrderMessage()