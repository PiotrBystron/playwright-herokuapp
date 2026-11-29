from playwright.sync_api import Page, expect


class SortableDataTablesPage:
    URL = "https://the-internet.herokuapp.com/tables"

    def __init__(self, page: Page):
        self.page = page
        self.table = page.locator("table").nth(0)
        self.rows = self.table.locator("tbody tr")

    def open(self):
        self.page.goto(self.URL, wait_until="commit")
        expect(self.rows).to_have_count(4)

    def get_row_count(self):
        return self.rows.count()

    def get_row_by_last_name(self, last_name: str):
        return self.rows.filter(has_text=last_name)