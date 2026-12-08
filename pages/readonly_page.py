from playwright.sync_api import Page, expect


class ReadOnlyPage:
    URL = "https://the-internet.herokuapp.com/readonly"

    def __init__(self, page: Page):
        self.page = page

        self.readonly_checkbox_switch = page.locator("#checkbox")

        self.readonly_input = page.locator("#textfield")
        self.always_readonly_input = page.locator("#always-readonly")
        self.disabled_input = page.locator("#disabled")

    def open(self):
        self.page.goto(self.URL)

    def click_checkbox(self):
        self.readonly_checkbox_switch.click()

    def input_should_be_readonly(self, locator):
        expect(locator).to_have_attribute("readonly", "")

    def input_should_be_disabled(self, locator):
        expect(locator).to_be_disabled()

    def input_should_not_be_editable(self, locator):
        expect(locator).not_to_be_editable()

    def type_text_to_textfield(self, text: str):
        self.readonly_input.fill(text)

    def textfield_should_have_value(self, text: str):
        expect(self.readonly_input).to_have_value(text)

