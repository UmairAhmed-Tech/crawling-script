from utils.reporter import capture_screen


class HomePage:
    def __init__(self, driver):
        self.driver = driver

    def verify(self):
        capture_screen(self.driver, "home")
        return True