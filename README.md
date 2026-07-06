# TMDB Discover UI Automation Framework

## Overview

This project automates the UI testing of the **TMDB Discover** application using **Python**, **Selenium WebDriver**, and **Pytest**.

The framework follows the **Page Object Model (POM)** design pattern, uses **JSON** for test data management, **Pytest** for execution, **Logging** for execution tracking, and generates **HTML reports** after execution.

**Application Under Test:**

https://tmdb-discover.surge.sh/

---

# Project Structure

```
July_test_automation_2026
│
├── logs/
│   └── automation.log
│
├── page_object/
│   ├── __init__.py
│   └── web_ui_object.py
│
├── report/
│   └── report.html
│
├── screenshots/
│
├── test_cases/
│   ├── conftest.py
│   └── test_web_ui.py
│
├── test_data/
│   └── web_ui_data.json
│
├── utilities/
│   ├── customLogger.py
│   └── read_json.py
│
├── pytest.ini
├── requirements.txt
└── README.md
```

---

# Technology Stack

| Tool | Purpose |
|------|---------|
| Python 3.13 | Programming Language |
| Selenium WebDriver | Browser Automation |
| Pytest | Test Framework |
| WebDriver Manager | Driver Management |
| pytest-html | HTML Reporting |
| JSON | Test Data |
| Logging | Execution Logs |

---

# Testing Strategy

The objective of this automation suite is to validate the core functionality of the TMDB Discover page.

The tests are divided into two categories:

## Sanity Tests

These tests verify that the primary UI components load correctly.

Covered scenarios:

- Verify Category options
- Verify Type dropdown values
- Verify Movie Genre list
- Verify TV Show Genre list

These tests execute quickly and help determine whether the application is stable enough for further testing.

---

## Regression Tests

Regression tests validate the application's filtering functionality.

Covered scenarios:

- Select Movie Type
- Select multiple Genres
- Select Start Year
- Select End Year
- Select Rating
- Verify filtered movie count

These tests ensure that existing functionality continues to work after application changes.

---

# Test Cases Covered

## TC01 - Verify Category Options

**Objective**

Verify that the Category section contains:

- Popular
- Trend
- Newest
- Top Rated

---

## TC02 - Verify Type Dropdown

Verify that the Type dropdown contains:

- Movie
- TV Shows

---

## TC03 - Verify Movie Genres

Verify all Movie genres are displayed correctly.

---

## TC04 - Verify TV Show Genres

Verify all TV Show genres are displayed correctly.

---

## TC05 - Verify Discover Filters

Steps:

- Select Movie
- Select Adventure, Animation and Comedy
- Select Start Year = 2024
- Select End Year = 2025
- Select Rating = 5

Verify that the expected number of filtered movie cards is displayed.

---

# Why These Test Cases?

The selected test cases cover the most important user journeys.

These include:

- Static UI validation
- Dropdown validation
- Dynamic filtering
- Multi-select functionality
- Business workflow validation

This provides good functional coverage while keeping the suite maintainable.

---

# Test Design Techniques Used

The following test design techniques were applied:

## 1. Positive Testing

Valid inputs were used to verify expected application behavior.

Example:

- Movie
- Adventure
- Animation
- Comedy
- Rating = 5

---

## 2. Equivalence Partitioning

Instead of testing every possible year or genre combination, representative values were selected.

Example:

Start Year = 2024

End Year = 2025

---

## 3. Data Driven Testing

All expected values are stored externally inside:

```
test_data/web_ui_data.json
```

This avoids hardcoding values inside test scripts.

---

## 4. Smoke / Regression Classification

Tests are categorized using Pytest markers.

```
@pytest.mark.sanity

@pytest.mark.regression
```

This allows selective execution.

---

# Design Patterns Used

## Page Object Model (POM)

All locators and page interactions are separated from the test scripts.

Benefits:

- Better maintainability
- Reusable methods
- Cleaner test scripts

---

## Data Driven Framework

Test data is maintained in JSON.

Benefits:

- Easy maintenance
- No hardcoded expected values
- Easy to extend

---

## Utility Pattern

Common reusable functionality is maintained separately.

Utilities include:

- Logger
- JSON Reader

---

## Fixture Design

Browser initialization is handled using Pytest Fixtures.

This avoids duplicate WebDriver code across test cases.

---

## Explicit Wait Strategy

The framework uses Explicit Waits instead of fixed waits.

Benefits:

- Stable execution
- Faster execution
- Reduced flaky tests

---

# Logging

Execution logs are generated in:

```
logs/automation.log
```

Logs include:

- Test start
- Page object calls
- Important execution steps
- Failure information

---

# Screenshots

Screenshots are captured automatically whenever a test fails.

Location:

```
screenshots/
```

Example:

```
test_category_options.png
```

---

# HTML Reports

Reports are generated automatically after execution.

Location:

```
report/report.html
```

The report contains:

- Test summary
- Passed tests
- Failed tests
- Execution time

---

# Running the Tests

## Install dependencies

```
pip install -r requirements.txt
```

---

## Execute all tests

```
pytest
```

---

## Execute only Sanity tests

```
pytest -m sanity
```

---

## Execute only Regression tests

```
pytest -m regression
```

---

## Generate HTML Report

```
pytest --html=report/report.html --self-contained-html
```

---

# Continuous Integration (CI) Approach

Although CI is not implemented as part of this assignment, the framework has been designed to integrate easily with GitHub Actions, Jenkins, or Azure DevOps.

## Proposed CI Workflow

### Step 1

Trigger pipeline on:

- Push
- Pull Request

---

### Step 2

Checkout source code.

```
git checkout
```

---

### Step 3

Install Python.

```
Python 3.13
```

---

### Step 4

Install project dependencies.

```
pip install -r requirements.txt
```

---

### Step 5

Execute automation suite.

```
pytest
```

or

```
pytest --html=report/report.html --self-contained-html
```

---

### Step 6

Publish execution artifacts.

Artifacts include:

- HTML Report
- Screenshots
- Logs

These artifacts can be downloaded directly from the CI pipeline for analysis.

---

# Example GitHub Actions Workflow

```yaml
name: UI Automation

on:
  push:
    branches:
      - main

  pull_request:
    branches:
      - main

jobs:

  selenium-tests:

    runs-on: ubuntu-latest

    steps:

    - uses: actions/checkout@v4

    - uses: actions/setup-python@v5
      with:
        python-version: '3.13'

    - name: Install dependencies
      run: pip install -r requirements.txt

    - name: Execute Tests
      run: pytest --html=report/report.html --self-contained-html

    - name: Upload Report
      uses: actions/upload-artifact@v4
      with:
        name: AutomationReport
        path: report/
```

---

# Defects Found

During automation, the following observations were identified.

### 1. Movie and TV genres are different

Movie and TV Show genres contain different values.

Automation validates both independently.

---

### 2. Genre dropdown closes after each selection

When multiple genres are selected, the dropdown automatically closes.

The automation reopens the dropdown before selecting the next genre.

---

### 3. Dynamic React IDs

Dropdown option IDs are dynamically generated.

Locators use `contains()` instead of hardcoded IDs to improve stability.

---

### 4. Synchronization Issues

Some elements load asynchronously.

Explicit waits were implemented to improve execution reliability.

---

# Future Improvements

The framework can be enhanced further by adding:

- Parallel execution using `pytest-xdist`
- Cross-browser execution
- Headless browser execution
- Docker support
- Allure Reporting
- Retry mechanism for flaky tests
- Environment-based configuration (Dev/UAT/Prod)
- CI/CD integration
- API and UI integration testing

---

# Author

**Balaji Siva**

Python | Selenium | Pytest | UI Automation