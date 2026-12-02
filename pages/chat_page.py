from playwright.sync_api import Page, expect


class ChatPage:
    URL = "https://the-internet.herokuapp.com/chat"

    def __init__(self, page: Page):
        self.page = page

        self.name_input = page.locator("#name")
        self.join_button = page.locator("#join")

        self.message_input = page.locator("#message")
        self.send_button = page.locator("#send")

        self.messages_ul = page.locator("#messages")
        self.users_list = page.locator("#users li")
        self.message_text = self.page.locator("#messages li.message span.text")


    def open(self):
        self.page.goto(self.URL)

    def messages_should_be_visible(self):
        expect(self.messages_ul).to_be_visible()

    def messages_should_be_not_visible(self):
        expect(self.messages_ul).not_to_be_visible()

    def click_join_button(self):
        self.join_button.click()

    def type_user_name(self, user_name: str):
        self.name_input.fill(user_name)

    def click_send_button(self):
        self.send_button.click()

    def type_message(self, message_text: str):
        self.message_input.fill(message_text)

    def first_message_should_have_text(self, text: str):
        expect(self.messages_ul.first).to_contain_text(text)

    def last_message_should_have_text(self, text: str):
        expect(self.message_text.last).to_have_text(text)