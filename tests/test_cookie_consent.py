from pages.cookie_consent_page import CookieConsentPage


def test_cookie_banner_is_visible(page):
    cookie_page = CookieConsentPage(page)
    cookie_page.open()
    cookie_page.cookie_banner_should_be_visible()
    assert cookie_page.get_cookie_value("cookie_consent") is None

def test_click_accept_all_button(page):
    cookie_page = CookieConsentPage(page)
    cookie_page.open()
    cookie_page.accept_all_cookies()
    cookie_page.cookie_banner_should_be_not_visible()
    assert cookie_page.get_cookie_value("cookie_consent") == "all"

def test_forget_my_choice(page):
    cookie_page = CookieConsentPage(page)
    cookie_page.open()

    cookie_page.accept_all_cookies()
    cookie_page.cookie_banner_should_be_not_visible()

    cookie_page.reset_consent_choice()
    cookie_page.cookie_banner_should_be_visible()
    assert cookie_page.get_cookie_value("cookie_consent") is None

def test_click_only_necessary_button(page):
    cookie_page = CookieConsentPage(page)
    cookie_page.open()
    cookie_page.only_necessary_cookies()
    cookie_page.cookie_banner_should_be_not_visible()
    assert cookie_page.get_cookie_value("cookie_consent") == "necessary"

def test_click_customize_button_with_analytics_cookies(page):
    cookie_page = CookieConsentPage(page)
    cookie_page.open()
    cookie_page.customize_cookies()
    cookie_page.customization_panel_should_be_visible()
    cookie_page.enable_analytics_cookies()
    cookie_page.save_cookie_settings()
    cookie_page.cookie_banner_should_be_not_visible()
    assert cookie_page.get_cookie_value("cookie_consent") == "all"

def test_click_customize_button_without_analytics_cookies(page):
    cookie_page = CookieConsentPage(page)
    cookie_page.open()
    cookie_page.customize_cookies()
    cookie_page.customization_panel_should_be_visible()
    cookie_page.save_cookie_settings()
    cookie_page.cookie_banner_should_be_not_visible()
    assert cookie_page.get_cookie_value("cookie_consent") == "necessary"