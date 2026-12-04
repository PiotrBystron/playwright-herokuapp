from playwright.sync_api import Page, expect


class ToastsPage:
    URL = "https://the-internet.herokuapp.com/toasts"

    def __init__(self, page: Page):
        self.page = page

        self.duration_input = page.locator("#duration")

        self.success_toast_button = page.locator("#success-toast")
        self.error_toast_button = page.locator("#error-toast")
        self.info_toast_button = page.locator("#info-toast")

        self.toasts = page.locator("#toasts .toast")
        self.toast_messages = page.locator("#toasts .toast-message")
        self.toast_close_buttons = page.locator("#toasts .toast-close")

        self.toast_count = page.locator("#toast-count")

    def open(self):
        self.page.goto(self.URL)

    def set_duration(self, duration: int):
        self.duration_input.fill(str(duration))

    def click_success_toast_button(self):
        self.success_toast_button.click()

    def click_error_toast_button(self):
        self.error_toast_button.click()

    def click_info_toast_button(self):
        self.info_toast_button.click()

    def toast_should_have_text(self, text: str):
        expect(self.toast_messages.last).to_have_text(text)

    def toast_should_be_visible(self):
        expect(self.toasts.last).to_be_visible()

    def toast_should_disappear(self):
        expect(self.toasts).to_have_count(0)

    def click_close_toast_button(self):
        self.toast_close_buttons.last.click()

    def toast_count_should_have_text(self, count: int):
        expect(self.toast_count).to_have_text(f"Toasts shown: {count}")