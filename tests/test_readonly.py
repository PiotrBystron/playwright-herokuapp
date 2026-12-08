from pages.readonly_page import ReadOnlyPage


def test_first_input_toggle_readonly_state(page):
    readonly_page = ReadOnlyPage(page)
    readonly_page.open()

    readonly_page.textfield_should_have_value("I am editable")
    readonly_page.type_text_to_textfield("test 1")
    readonly_page.textfield_should_have_value("test 1")

    readonly_page.click_checkbox()
    readonly_page.input_should_be_readonly(readonly_page.readonly_input)
    readonly_page.input_should_not_be_editable(readonly_page.always_readonly_input)
    readonly_page.textfield_should_have_value("You cannot change me")

    readonly_page.click_checkbox()
    readonly_page.textfield_should_have_value("I am editable")
    readonly_page.type_text_to_textfield("test 2")
    readonly_page.textfield_should_have_value("test 2")


def test_second_input_should_be_always_readonly(page):
    readonly_page = ReadOnlyPage(page)
    readonly_page.open()

    readonly_page.input_should_be_readonly(readonly_page.always_readonly_input)
    readonly_page.input_should_not_be_editable(readonly_page.always_readonly_input)

def test_third_input_should_be_disabled(page):
    readonly_page = ReadOnlyPage(page)
    readonly_page.open()

    readonly_page.input_should_be_disabled(readonly_page.disabled_input)
    readonly_page.input_should_not_be_editable(readonly_page.disabled_input)