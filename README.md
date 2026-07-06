# TMDB Discover Automation Framework

This project is a Selenium + PyTest automation framework developed using the Page Object Model (POM) design pattern to automate the TMDB Discover web application.

## Tech Stack

- Python 3.13
- Selenium
- PyTest
- PyTest HTML Report
- WebDriver Manager
- JSON Test Data
- Logging

---

## Project Structure

```
July_test_automation_2026
│
├── logs
│   └── automation.log
│
├── page_object
│   ├── __init__.py
│   └── web_ui_object.py
│
├── report
│   └── report.html
│
├── screenshots
│
├── test_cases
│   ├── conftest.py
│   └── test_web_ui.py
│
├── test_data
│   └── web_ui_data.json
│
├── utilities
│   ├── customLogger.py
│   └── read_json.py
│
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone <repository_url>
```

Navigate to the project

```bash
cd July_test_automation_2026
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Execute All Tests

```bash
pytest
```

---

## Execute Sanity Tests

```bash
pytest -m sanity
```

---

## Execute Regression Tests

```bash
pytest -m regression
```

---

## Execute a Single Test File

```bash
pytest test_cases/test_web_ui.py
```

---

## Execute a Single Test Case

```bash
pytest test_cases/test_web_ui.py::TestWebFunction::test_category_options
```

---

## HTML Report

After execution, the report is generated at:

```
report/report.html
```

Open the report in any web browser.

---

## Screenshots

If a test fails, a screenshot is automatically saved under:

```
screenshots/
```

Example:

```
screenshots/
    test_category_options.png
    test_type_list.png
    test_genre_list.png
```

---

## Logging

Execution logs are generated in:

```
logs/automation.log
```

---

## Test Data

All expected values are maintained in:

```
test_data/web_ui_data.json
```

This makes the framework data-driven and easier to maintain.

---

## Framework Features

- Selenium WebDriver
- Page Object Model (POM)
- Explicit Waits
- JSON-based Test Data
- HTML Reports
- Logging
- Screenshot Capture on Failure
- Sanity & Regression Test Execution
- Chrome & Firefox Browser Support

---

## Supported Browsers

- Google Chrome
- Mozilla Firefox

---

## Author

**Balaji SS**

Automation Test Engineer