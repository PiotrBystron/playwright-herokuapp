from playwright.sync_api import Page


class LargeFormPage:
    URL = "https://the-internet.herokuapp.com/large_form"

    def __init__(self, page: Page):
        self.page = page

        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.email = page.locator("#email")
        self.password = page.locator("#password")
        self.nickname = page.locator("#nickname")

        self.birthday = page.locator("#birthday")
        self.age = page.locator("#number")
        self.country_select = page.locator("#country")
        self.languages_select = page.locator('select[name="languages[]"]')
        self.about_you = page.locator("#bio")

        self.contact_email_radio = page.locator('input[name="contact"][value="email"]')
        self.contact_phone_radio = page.locator('input[name="contact"][value="phone"]')
        self.contact_none_radio = page.locator('input[name="contact"][value="none"]')
        self.interest_testing_checkbox = page.locator('input[name="interests[]"][value="testing"]')
        self.interest_automation_checkbox = page.locator('input[name="interests[]"][value="automation"]')
        self.interest_devops_checkbox = page.locator('input[name="interests[]"][value="devops"]')
        self.experience_slider = page.locator("#experience")
        self.experience_value = page.locator("#experience-value")
        self.favorite_color_input = page.locator('input[name="color"]')

        self.terms = page.locator("#terms")

        self.submit = page.locator("#submit")
        self.reset_button = page.locator('button[type="reset"]')

    def open(self):
        self.page.goto(self.URL)