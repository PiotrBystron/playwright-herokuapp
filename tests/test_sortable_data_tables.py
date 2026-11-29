from pages.sortable_data_tables_page import SortableDataTablesPage
from playwright.sync_api import expect


def test_table_has_four_rows(page):
    table = SortableDataTablesPage(page)

    table.open()

    assert table.get_row_count() == 4


def test_find_user_by_last_name(page):
    table = SortableDataTablesPage(page)

    table.open()

    row = table.get_row_by_last_name("Smith")

    expect(row).to_contain_text("John")
    expect(row).to_contain_text("$50.00")