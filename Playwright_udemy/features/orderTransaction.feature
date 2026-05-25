Feature: Order Transaction
    Tests related to Order transactions

  Scenario Outline: Verify order successful message shown in details page
    Given Place the item order with <username> and <password>
    And The user is on landing page
    When I log into portal with <username> and <password>
    And I navigate to order page
    And Select the orderID
    Then Order message is successfully displayed
    Examples:
      | username          | password   |
      |anshika@gmail.com  |Iamking@000 |