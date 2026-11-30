from playwright.sync_api import Page, expect


class CookieConsentPage:
    URL = "https://the-internet.herokuapp.com/cookie_consent"

    def __init__(self, page: Page):
        self.page = page

        self.cookie_banner = page.locator("#cookie-banner")
        self.cookie_settings_banner = page.locator("#cookie-settings")

        self.cookie_accept_all_button = page.locator("#accept-all")
        self.cookie_only_necessary_button = page.locator("#reject-all")
        self.cookie_customize_button = page.locator("#customize")
        self.cookie_analytics_cookies_button = page.locator("#analytics-cookies")
        self.cookie_save_settings_button = page.locator("#save-settings")
        self.reset_consent = page.locator("#reset-consent")

    def open(self):
        self.page.goto(self.URL)

    def cookie_banner_should_be_visible(self):
        expect(self.cookie_banner).to_be_visible()

    def cookie_banner_should_be_not_visible(self):
        expect(self.cookie_banner).not_to_be_visible()

    def customization_panel_should_be_visible(self):
        expect(self.cookie_settings_banner).to_be_visible()

    def accept_all_cookies(self):
        self.cookie_accept_all_button.click()

    def only_necessary_cookies(self):
        self.cookie_only_necessary_button.click()

    def customize_cookies(self):
        self.cookie_customize_button.click()

    def enable_analytics_cookies(self):
        self.cookie_analytics_cookies_button.click()

    def save_cookie_settings(self):
        self.cookie_save_settings_button.click()

    def reset_consent_choice(self):
        self.reset_consent.click()

    def get_cookie_value(self, cookie_name: str):
        cookies = self.page.context.cookies()

        for cookie in cookies:
            if cookie["name"] == cookie_name:
                return cookie["value"]

        return None