from appium.webdriver.common.appiumby import AppiumBy
from utils.reporter import capture_screen


class PremiumPage:
    def __init__(self, driver):
        self.driver = driver

    def close(self):
        capture_screen(self.driver, "premium")

        try:
            self.driver.find_element(
                AppiumBy.ID,
                "crossLeft"
            ).click()
        except:
            pass