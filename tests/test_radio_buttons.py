from pages.radio_buttons_page import RadioButtonsPage


def test_open_radio_buttons(page):
    radio_page = RadioButtonsPage(page)
    radio_page.open()

    radio_page.radio_should_be_checked(radio_page.blue_radio)
    radio_page.radio_should_not_be_checked(radio_page.red_radio)
    radio_page.radio_should_not_be_checked(radio_page.green_radio)

    radio_page.radio_should_not_be_checked(radio_page.football_radio)
    radio_page.radio_should_not_be_checked(radio_page.tennis_radio)
    radio_page.radio_should_not_be_checked(radio_page.hockey_radio)

    radio_page.result_should_have_text("Color: blue, Sport: none")

def test_select_red_and_football_color(page):
    radio_page = RadioButtonsPage(page)
    radio_page.open()

    radio_page.select_red()
    radio_page.select_football()

    radio_page.radio_should_be_checked(radio_page.red_radio)
    radio_page.radio_should_not_be_checked(radio_page.blue_radio)
    radio_page.radio_should_not_be_checked(radio_page.green_radio)

    radio_page.radio_should_be_checked(radio_page.football_radio)
    radio_page.radio_should_not_be_checked(radio_page.tennis_radio)

    radio_page.result_should_have_text("Color: red, Sport: football")

def test_select_green_and_tennis_color(page):
    radio_page = RadioButtonsPage(page)
    radio_page.open()

    radio_page.select_green()
    radio_page.select_tennis()

    radio_page.radio_should_be_checked(radio_page.green_radio)
    radio_page.radio_should_not_be_checked(radio_page.red_radio)
    radio_page.radio_should_not_be_checked(radio_page.blue_radio)

    radio_page.radio_should_be_checked(radio_page.tennis_radio)
    radio_page.radio_should_not_be_checked(radio_page.football_radio)
    
    radio_page.result_should_have_text("Color: green, Sport: tennis")

def test_select_blue_color(page):
    radio_page = RadioButtonsPage(page)
    radio_page.open()

    radio_page.select_red()
    radio_page.select_green()
    radio_page.select_blue()

    radio_page.radio_should_be_checked(radio_page.blue_radio)
    radio_page.radio_should_not_be_checked(radio_page.red_radio)

    radio_page.result_should_have_text("Color: blue, Sport: none")


def test_try_to_select_hockey(page):
    radio_page = RadioButtonsPage(page)
    radio_page.open()

    radio_page.hockey_radio.click(force=True)

    radio_page.radio_should_be_disabled(radio_page.hockey_radio)
    radio_page.radio_should_not_be_checked(radio_page.hockey_radio)

    radio_page.result_should_have_text("Color: blue, Sport: none")
