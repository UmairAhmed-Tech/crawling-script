from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.reporter import capture_screen


class LanguagePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # ✅ KEEP THIS NAME (matches your test)
    def select_language(self):
        capture_screen(self.driver, "language_screen")

        # Try primary button
        try:
            el = self.wait.until(
                EC.element_to_be_clickable((
                    AppiumBy.ID,
                    "com.vpn.fast.connect.safe.vpn:id/btn_language"
                ))
            )
            el.click()
            print("Clicked btn_language")
            return

        except Exception as e:
            print("btn_language not found:", e)

        