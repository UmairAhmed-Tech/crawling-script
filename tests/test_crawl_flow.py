from pages.splash_page import SplashPage
from pages.language_page import LanguagePage
from pages.terms_page import TermsPage
from pages.premium_page import PremiumPage
from pages.home_page import HomePage


def test_complete_flow(driver):
    SplashPage(driver).open()
    LanguagePage(driver).select_language()
    TermsPage(driver).accept()
    PremiumPage(driver).close()

    assert HomePage(driver).verify()