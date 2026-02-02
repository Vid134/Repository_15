Feature: Classify Portal Login and Logout
  Background:
    Given I launch the Classify portal

  Scenario: Successful Login
    When I login with Valid email and password
    Then I should be redirected to the homepage

  Scenario: Unsuccessful Login
    When I login with Invalid email and password
    Then I should see an error message

  Scenario: Validate Input Credentials
    Then email and Password input boxes should be visible

  Scenario: Validate Submit button
    Then Submit button should be enabled

  Scenario: Validate Sign out Functionality
    When I login with Valid email and password
    Then Pop up button and sign out button should be enabled
    Then I logout successfully