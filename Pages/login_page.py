from selenium.webdriver.common.by import By  ##imports by class to define locator strategies
from selenium.webdriver.support.wait import WebDriverWait   ##imports explicit wait class
from selenium.webdriver.support import expected_conditions as EC   ##imports selenium ec for visibilty clickabilty
from selenium.common.exceptions import NoSuchElementException  ##impotts exception class

##Defines a page object class represents the login page of an application
class LoginPage:
    def __init__(self, driver):   ##constructor method
        self.driver = driver  ##allows all methods to use overflow
        self.wait = WebDriverWait(self.driver, 10)   ##creates explicit wait with 10secs
        self.email_input = (By.ID, "useremail")  ##locator for email input field
        self.password_input = (By.ID, "password")  ##locator for password field
        self.login_button = (By.ID, "loginBtn")  ##locator foe login button
        self.pop_button = (By.ID,"account-pop-button")   ##locator for pop button
        self.sign_out_button = (By.XPATH,"//a[contains(text(),'Sign out')]")    ##locator for signout
        self.error_message = (By.XPATH, "//div[@id='toastContainer']")   #locator for error message

##Takes email as parameter,method to enter email
    def enter_email(self, useremail):
        self.wait.until(EC.visibility_of_element_located(self.email_input)).send_keys(useremail)
        #WAits until email field is visible then type email

    ##Takes email as parameter,method to enter password
    def enter_password(self, password):
        self.wait.until(EC.visibility_of_element_located(self.password_input)).send_keys(password)
      # WAits until email field is visible then type password

    ##method to click login
    def click_login_button(self):
        self.wait.until(EC.element_to_be_clickable(self.login_button)).click()
        ## waits until button is clickable and clicks it

##method to click pop button
    def click_pop_button(self):
        self.wait.until(EC.element_to_be_clickable(self.pop_button)).click()
        ##ensures the pop button is visble

##method to signout
    def click_sign_out_button(self):
        self.wait.until(EC.element_to_be_clickable(self.sign_out_button)).click()
        ##waits for signout button and clicks it

##Error message check
    def get_error_message(self):
        try:
            self.wait.until(EC.text_to_be_present_in_element(self.error_message , "Incorrect mail id/ password"))
        except NoSuchElementException:
            return False
        ##strats exception handlimg ,waits until error text apears,confirms error message content
        ##returns true if message appears
        ##returns false if error not displayed