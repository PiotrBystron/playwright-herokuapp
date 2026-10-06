# UI Tests with Playwright

A sample UI automation project demonstrating web testing using Python, Pytest, and Playwright.

The project uses the public test website:
https://the-internet.herokuapp.com

## Features

- Page Object Model (POM)
- Pytest test framework
- Playwright browser automation
- Semantic locators
- Parameterized tests
- Handling JavaScript dialogs
- File upload and download
- Multiple browser windows
- HTTP response validation
- Clear project structure
- Easy to extend with new test cases

## Test Scenarios

### Checkboxes

- Verify checkbox states
- Check and uncheck checkboxes

### Add/Remove Elements

- Add a single element
- Add multiple elements
- Remove elements
- Verify the number of Delete buttons

### Login

- Successful login
- Invalid username
- Invalid password
- Login and logout flow

### Dropdown

- Verify default option
- Select options from dropdown
- Verify selected option

### Dynamic Controls

- Remove and add checkbox
- Enable and disable input
- Verify input state

### Dynamic Loading

- Handle elements hidden during loading
- Handle dynamically created elements
- Wait for loading to complete

### JavaScript Alerts

- Handle JavaScript alert
- Accept and dismiss confirmation dialog
- Enter text into JavaScript prompt
- Verify dialog results

### File Upload

- Upload a text file
- Verify uploaded file
- Attempt upload without selecting a file

### Multiple Windows

- Open a new browser window
- Verify content in the new window

### File Download

- Download a file
- Verify downloaded filename

### Hovers

- Hover over users
- Verify user information
- Verify profile links
- Verify profile URL after clicking

### Status Codes

- Verify HTTP 200 response
- Verify HTTP 301 response
- Verify HTTP 404 response
- Verify HTTP 500 response

### Key Presses

- Test keyboard input
- Verify key press results
- Test special keys supported by the page

### Notification Messages

- Trigger notification
- Verify notification message

### Context Menu

- Perform right-click
- Handle JavaScript dialog
- Verify context menu message

## Project Structure

```
playwright-herokuapp/
│
├── pages/
│   ├── add_remove_elements_page.py
│   ├── checkboxes_page.py
│   ├── context_menu_page.py
│   ├── dropdown_page.py
│   ├── dynamic_controls_page.py
│   ├── dynamic_loading_page.py
│   ├── file_upload_page.py
│   ├── file_download_page.py
│   ├── hovers_page.py
│   ├── javascript_alerts_page.py
│   ├── key_presses_page.py
│   ├── login_page.py
│   ├── notification_messages_page.py
│   ├── status_codes_page.py
│   └── windows_page.py
│
├── tests/
│   ├── test_add_remove_elements.py
│   ├── test_checkboxes.py
│   ├── test_context_menu.py
│   ├── test_dropdown.py
│   ├── test_dynamic_controls.py
│   ├── test_dynamic_loading.py
│   ├── test_file_download.py
│   ├── test_file_upload.py
│   ├── test_hovers.py
│   ├── test_javascript_alerts.py
│   ├── test_key_presses.py
│   ├── test_login.py
│   ├── test_notification_messages.py
│   ├── test_status_codes.py
│   └── test_windows.py
│
├── test_data/
│   └── test.txt
│
├── pytest.ini
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/PiotrBystron/playwright-herokuapp.git
cd playwright-herokuapp
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Playwright browsers:

```bash
playwright install
```

## Run the tests

Run all tests:

```bash
pytest
```

Run all tests and generate an HTML report:

```bash
pytest --html=report.html --self-contained-html
```

A detailed test report will be generated as `report.html` in the project directory.
