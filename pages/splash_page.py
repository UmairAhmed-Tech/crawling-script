import time
from utils.reporter import capture_screen


class SplashPage:
    def __init__(self, driver):
        self.driver = driver

    def open(self):
        time.sleep(5)
        capture_screen(self.driver, "splash")