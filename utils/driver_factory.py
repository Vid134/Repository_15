from selenium import webdriver  ##imports selenium webdriver module
from selenium.webdriver.chrome.options import Options  ##imports chrome options class

###defines  a driver factory class
class DriverFactory:
    @staticmethod      ##declares a static method
    def get_driver():
        options = Options()  ##create a chrome options object
        options.add_argument("--start-maximized")   #open sin maximized mode
        driver = webdriver.Chrome(options=options) ##launches chrome browser with given options
        return driver  ##returns the browser instance