from pages.chat_page import ChatPage


def test_open_chat(page):
    chat_page = ChatPage(page)
    chat_page.open()
    chat_page.messages_should_be_not_visible()
    
def test_join_user_to_chat(page):
    chat_page = ChatPage(page)
    chat_page.open()
    chat_page.type_user_name("Test")
    chat_page.click_join_button()
    chat_page.messages_should_be_visible()
    chat_page.first_message_should_have_text("Test joined")

def test_type_message(page):
    chat_page = ChatPage(page)
    chat_page.open()
    chat_page.type_user_name("Test")
    chat_page.click_join_button()

    chat_page.type_message("123")
    chat_page.click_send_button()
    chat_page.last_message_should_have_text("123")


def test_message_max_length(page):
    chat_page = ChatPage(page)
    chat_page.open()
    chat_page.type_user_name("Test")
    chat_page.click_join_button()

    message = "A" * 500
    chat_page.type_message(message)
    chat_page.click_send_button()

    chat_page.last_message_should_have_text(message)

def test_message_max_length_plus_1(page):
    chat_page = ChatPage(page)
    chat_page.open()
    chat_page.type_user_name("Test")
    chat_page.click_join_button()

    message = "A" * 501
    expected_message = "A" * 500

    chat_page.type_message(message)
    chat_page.click_send_button()

    chat_page.last_message_should_have_text(expected_message)


def test_username_max_length(page):
    chat_page = ChatPage(page)
    chat_page.open()

    username = "A" * 30
    chat_page.type_user_name(username)
    chat_page.click_join_button()

    chat_page.first_message_should_have_text(f"{username} joined")

def test_username_max_length_plus_1(page):
    chat_page = ChatPage(page)
    chat_page.open()

    username = "A" * 31
    expected_username = "A" * 30

    chat_page.type_user_name(username)
    chat_page.click_join_button()

    chat_page.first_message_should_have_text(f"{expected_username} joined")


def test_send_multiple_messages(page):
    chat_page = ChatPage(page)
    chat_page.open()
    chat_page.type_user_name("Test")
    chat_page.click_join_button()

    chat_page.type_message("First message")
    chat_page.click_send_button()

    chat_page.type_message("Second message")
    chat_page.click_send_button()

    chat_page.last_message_should_have_text("Second message")


def test_two_users_can_chat(page):
    user1 = "User1"
    user2 = "User2"
    message = "User 2 test message"

    # First user 
    chat_page = ChatPage(page)
    chat_page.open()

    chat_page.type_user_name(user1)
    chat_page.click_join_button()
    chat_page.messages_should_be_visible()
    chat_page.first_message_should_have_text(f"{user1} joined")


    # Second user
    chat_page_2 = ChatPage(page)
    chat_page_2.open()

    chat_page_2.type_user_name(user2)
    chat_page_2.click_join_button()
    chat_page_2.first_message_should_have_text(f"{user2} joined")

    chat_page_2.type_message(message)
    chat_page_2.click_send_button()

    # Check message from User2 to User1
    chat_page.last_message_should_have_text(message)
