from pages.toasts_page import ToastsPage, expect


def test_open_toasts(page):
    toasts_page = ToastsPage(page)
    toasts_page.open()

    toasts_page.toast_count_should_have_text(0)

def test_success_toast(page):
    toasts_page = ToastsPage(page)
    toasts_page.open()

    toasts_page.click_success_toast_button()

    toasts_page.toast_should_be_visible()
    toasts_page.toast_should_have_text("Saved successfully")
    toasts_page.toast_count_should_have_text(1)

def test_error_toast(page):
    toasts_page = ToastsPage(page)
    toasts_page.open()

    toasts_page.click_error_toast_button()

    toasts_page.toast_should_be_visible()
    toasts_page.toast_should_have_text("Something went wrong")
    toasts_page.toast_count_should_have_text(1)

def test_info_toast(page):
    toasts_page = ToastsPage(page)
    toasts_page.open()

    toasts_page.click_info_toast_button()

    toasts_page.toast_should_be_visible()
    toasts_page.toast_should_have_text("Here is some information")
    toasts_page.toast_count_should_have_text(1)

def test_display_30_toasts(page):
    toasts_page = ToastsPage(page)
    toasts_page.open()

    for _ in range(0, 10):
        toasts_page.click_success_toast_button()
        toasts_page.click_error_toast_button()
        toasts_page.click_info_toast_button()

    expect(toasts_page.toasts).to_have_count(30)
    toasts_page.toast_count_should_have_text(30)

def test_success_toast_should_disappear(page):
    toasts_page = ToastsPage(page)
    toasts_page.open()

    toasts_page.set_duration(1000)
    toasts_page.click_success_toast_button()

    toasts_page.toast_should_be_visible()
    toasts_page.toast_should_have_text("Saved successfully")
    toasts_page.toast_count_should_have_text(1)
    toasts_page.wait_for_toast_to_disappear(1100)

def test_error_toast_should_disappear(page):
    toasts_page = ToastsPage(page)
    toasts_page.open()

    toasts_page.set_duration(1000)
    toasts_page.click_error_toast_button()

    toasts_page.toast_should_be_visible()
    toasts_page.toast_should_have_text("Something went wrong")
    toasts_page.toast_count_should_have_text(1)

    toasts_page.wait_for_toast_to_disappear(1100)

def test_info_toast_should_disappear(page):
    toasts_page = ToastsPage(page)
    toasts_page.open()

    toasts_page.set_duration(1000)
    toasts_page.click_info_toast_button()

    toasts_page.toast_should_be_visible()
    toasts_page.toast_should_have_text("Here is some information")
    toasts_page.toast_count_should_have_text(1)

    toasts_page.wait_for_toast_to_disappear(1100)

def test_click_duration_link(page):
    toasts_page = ToastsPage(page)
    toasts_page.open()

    toasts_page.click_duration_link()
    toasts_page.click_success_toast_button()

    toasts_page.toast_should_be_visible()
    toasts_page.toast_should_have_text("Saved successfully")
    toasts_page.toast_count_should_have_text(1)
    toasts_page.wait_for_toast_to_disappear(1100)

def test_click_close_toast(page):
    toasts_page = ToastsPage(page)
    toasts_page.open()

    toasts_page.set_duration(9999)
    toasts_page.click_success_toast_button()

    toasts_page.toast_should_be_visible()
    toasts_page.toast_should_have_text("Saved successfully")
    toasts_page.toast_count_should_have_text(1)

    toasts_page.click_close_toast_button()
    toasts_page.wait_for_toast_to_disappear(500)

def test_toast_with_zero_duration_stays_visible(page):
    toasts_page = ToastsPage(page)
    toasts_page.open()

    toasts_page.set_duration(0)
    toasts_page.click_success_toast_button()

    toasts_page.toast_should_be_visible()
    toasts_page.toast_should_have_text("Saved successfully")

def test_toast_counter_after_closing_toast(page):
    toasts_page = ToastsPage(page)
    toasts_page.open()

    toasts_page.set_duration(0)

    toasts_page.click_success_toast_button()
    toasts_page.click_error_toast_button()

    toasts_page.toast_count_should_have_text(2)
    toasts_page.click_close_toast_button()
    toasts_page.toast_count_should_have_text(2)

def test_close_toasts_when_multiple_are_visible(page):
    toasts_page = ToastsPage(page)
    toasts_page.open()

    toasts_page.set_duration(0)

    toasts_page.click_success_toast_button()
    toasts_page.click_error_toast_button()
    toasts_page.click_info_toast_button()

    toasts_page.toast_count_should_have_text(3)
    toasts_page.click_close_toast_button()
    expect(toasts_page.toasts).to_have_count(2)
    toasts_page.click_close_toast_button()
    expect(toasts_page.toasts).to_have_count(1)
    toasts_page.click_close_toast_button()
    expect(toasts_page.toasts).to_have_count(0)