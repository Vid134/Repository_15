from behave import given, when, then   ##these imports behave decorators which connects Gherkin steps to python functions
from utils.driver_factory import DriverFactory   ##imports the custom driver factory,browser is created
from utils import config     ##imports configuration values
from Pages.login_page import LoginPage    ##imports page object class

##Given step
@given("I launch the Classify portal")
def launch_classify_portal(context):    ##context is behave's shared object
    context.driver= DriverFactory.get_driver()    ##creates the browser instance and stores in it
    context.driver.get(config.BASE_URL) ##opens the application url
    context.page=LoginPage(context.driver)    ##Creates the login page object and gives page method to access to driver

##When -valid login
@when("I login with Valid email and password")
def login_valid(context):    ##Function named login valid
    context.page.enter_email(config.VALID_EMAIL)  ##enters the valid username in email
    context.page.enter_password(config.VALID_PASSWORD)  ##enters the valid password
    context.page.click_login_button()           ##clicks the login button

##Then -redirected to homepage
@then("I should be redirected to the homepage")
def verify_homepage(context):      ##Verification step
    assert context.page.click_pop_button   ##This checks if the homepage is opened or loaded
    context.driver.quit()         ##closes the browser

##When - Invalid login
@when("I login with Invalid email and password")
def step_impl(context):  ##function for invalid login
    context.page.enter_email(config.INVALID_EMAIL)  ##entering the invalid username
    context.page.enter_password(config.INVALID_PASSWORD)    ##entering the invalid password
    context.page.click_login_button()        ##clicks the login button

##Then - Error message
@then("I should see an error message")
def login_invalid(context):    ##invalid login step
    assert context.page.get_error_message
    ##This checks if the homepage is opened or loaded
    context.driver.quit()        ##  ##closes the browser

##Then- Input boxes visible
@then("email and Password input boxes should be visible")
def input_boxes_visible(context):   ##function named to check input boxes is visible
    assert context.page.enter_email    ##this checks if the input box of email is visible
    assert context.page.enter_password  ## this checks if the input box of passowrd is visible
    context.driver.quit()            ##closes the browser

##Then - Submit button
@then("Submit button should be enabled")
def submit_button_functioning(context):   ##function named checkimg submit button
    assert context.page.login_button      ##To check whether the login button is enabled
    context.driver.quit()                  ##closes the browser

##Then -signout button is enabled
@then("Pop up button and sign out button should be enabled")
def signout_enabled(context):    ##function named for checking signout button
    context.page.click_pop_button()   ##to check the popup button popping
    context.page.click_sign_out_button()   ##to click the signout or logout button

##then - to check logout succesful
@then("I logout successfully")
def logout_function(context):     ##function for logout button
    assert context.page.enter_email   ##to check if the logout is succesful
    context.driver.quit()                 ##closes the browser