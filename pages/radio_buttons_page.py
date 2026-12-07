from playwright.sync_api import Page, expect


class RadioButtonsPage:
    URL = "https://the-internet.herokuapp.com/radio_buttons"

    def __init__(self, page: Page):
        self.page = page

        self.red_radio = page.locator("#red")
        self.blue_radio = page.locator("#blue")
        self.green_radio = page.locator("#green")

        self.football_radio = page.locator('input[value="football"]')
        self.tennis_radio = page.locator('input[value="tennis"]')
        self.hockey_radio = page.locator('input[value="hockey"]')

        self.result = page.locator("#result")

    def open(self):
        self.page.goto(self.URL)

    def select_red(self):
        self.red_radio.check()

    def select_blue(self):
        self.blue_radio.check()

    def select_green(self):
        self.green_radio.check()

    def select_football(self):
        self.football_radio.check()

    def select_tennis(self):
        self.tennis_radio.check()

    def radio_should_be_checked(self, radio):
        expect(radio).to_be_checked()

    def radio_should_not_be_checked(self, radio):
        expect(radio).not_to_be_checked()

    def radio_should_be_disabled(self, radio):
        expect(radio).to_be_disabled()

    def result_should_have_text(self, text: str):
        expect(self.result).to_have_text(text)