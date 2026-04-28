import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

from config.capabilities import CAPS, APPIUM_SERVER


@pytest.fixture(scope="function")
def driver():
    options = UiAutomator2Options().load_capabilities(CAPS)

    driver = webdriver.Remote(
        command_executor=APPIUM_SERVER,
        options=options
    )

    driver.implicitly_wait(10)

    yield driver

    driver.quit()