from appium.webdriver.common.appiumby import AppiumBy
from utils.reporter import capture_screen


class TermsPage:
    def __init__(self, driver):
        self.driver = driver

    def accept(self):
        capture_screen(self.driver, "terms")

        try:
            self.driver.find_element(
                AppiumBy.ID,
                "com.vpn.fast.connect.safe.vpn:id/btnAgree"
            ).click()
        except:
            pass