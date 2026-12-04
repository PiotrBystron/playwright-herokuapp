from pages.toasts_page import ToastsPage


def test_open_toasts(page):
    toasts_page = ToastsPage(page)
    toasts_page.open()

    toasts_page.toast_count_should_have_text(0)

def test_success_toast(page):
    toasts_page = ToastsPage(page)
    toasts_page.open()

    toasts_page.set_duration(1000)
    toasts_page.click_success_toast_button()

    toasts_page.toast_should_be_visible()
    toasts_page.toast_should_have_text("Saved successfully")
    toasts_page.toast_count_should_have_text(1)
