from pages.large_form_page import LargeFormPage


def test_large_form(page):
    large_form = LargeFormPage(page)
    large_form.open()
