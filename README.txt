# QA Test Project — Login Page Automation with Selenium

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Selenium](https://img.shields.io/badge/Selenium-Web%20Automation-green?logo=selenium)
![Chrome](https://img.shields.io/badge/Browser-Google%20Chrome-yellow?logo=googlechrome)
![Testing](https://img.shields.io/badge/Testing-Functional%20Testing-orange)
![Status](https://img.shields.io/badge/Project-Completed-success)

## 📌 Project Overview

This project demonstrates a **QA functional testing workflow for a web application login page**, combining **manual test case design** with **automated browser testing using Selenium and Python**.

The project was created to simulate a real-world QA testing process where application functionality is validated through predefined test scenarios, automated test execution, screenshots, and structured bug reporting.

The testing workflow covers:

* Manual functional test case creation
* Positive and negative login scenarios
* Automated valid-login testing
* Browser automation using Selenium WebDriver
* Automated screenshot capture
* Bug identification and documentation
* Test execution evidence
* Structured QA documentation

The project follows a practical testing approach that can be extended to larger web applications and CI/CD-based automated testing environments.

---

## 🎯 Project Objectives

The primary objectives of this project are to:

1. Validate the functionality of a web application's login page.
2. Design structured manual test cases for different login scenarios.
3. Automate important login functionality using Selenium.
4. Verify expected and actual application behavior.
5. Capture screenshots as execution evidence.
6. Document discovered issues using a structured bug report.
7. Demonstrate a complete basic QA testing workflow.
8. Maintain testing artifacts in a version-controlled GitHub repository.

---

## 🧪 Testing Scope

The project focuses primarily on the **Login functionality** of the application.

### Functional Areas Tested

* Valid username/email and password
* Invalid username/email
* Invalid password
* Empty username/email
* Empty password
* Empty login form submission
* Login button functionality
* Error message validation
* Successful login behavior
* Basic UI behavior
* Basic performance observations

---

## 🔍 Testing Approach

The project uses two complementary testing approaches.

### 1. Manual Testing

Manual test scenarios are documented in an Excel spreadsheet.

Each test case contains relevant information such as:

* Test Case ID
* Test Scenario
* Test Description
* Preconditions
* Test Steps
* Test Data
* Expected Result
* Actual Result
* Status
* Priority

Manual testing helps validate application behavior across multiple positive and negative scenarios.

### 2. Automated Testing

Selenium with Python is used to automate the primary valid-login scenario.

The automated test:

1. Launches Google Chrome.
2. Opens the target login page.
3. Locates the required login elements.
4. Enters valid credentials.
5. Submits the login form.
6. Validates the expected result.
7. Prints the test result in the terminal.
8. Captures a screenshot as test evidence.

---

## 🛠️ Technology Stack

| Technology                | Purpose                                    |
| ------------------------- | ------------------------------------------ |
| **Python 3.x**            | Test automation programming language       |
| **Selenium WebDriver**    | Browser automation                         |
| **webdriver-manager**     | Automatic ChromeDriver management          |
| **Google Chrome**         | Browser under test                         |
| **Excel / Google Sheets** | Manual test cases and bug documentation    |
| **VS Code**               | Development and test execution environment |
| **Git & GitHub**          | Version control and project documentation  |

---

## 📁 Project Structure

```text
QA-Test-Project-Login-Selenium/
│
├── test_login.py
├── test_invalid_login.py
│
├── Test_Cases.xlsx
├── Bug_Report.xlsx
│
├── Screenshots/
│   └── login_result.png
│
├── README.md
└── requirements.txt
```

> `test_invalid_login.py` is optional and can be included if negative login scenarios have been automated.

---

## 📄 Project Files

### `test_login.py`

Main Selenium automation script responsible for testing the valid login scenario.

The script performs browser interaction, validates the login result, displays the execution status, and saves a screenshot.

### `test_invalid_login.py`

Optional automation script for validating negative login scenarios such as:

* Invalid username
* Invalid password
* Incorrect credentials
* Login failure behavior

### `Test_Cases.xlsx`

Contains manually designed login test cases covering both positive and negative scenarios.

Example scenarios include:

| Test Case | Scenario                     | Type     |
| --------- | ---------------------------- | -------- |
| TC-001    | Login with valid credentials | Positive |
| TC-002    | Login with invalid password  | Negative |
| TC-003    | Login with invalid username  | Negative |
| TC-004    | Login with empty username    | Negative |
| TC-005    | Login with empty password    | Negative |
| TC-006    | Submit empty login form      | Negative |

### `Bug_Report.xlsx`

Contains documented application issues discovered during testing.

Bug reports include information such as:

* Bug ID
* Bug Title
* Description
* Steps to Reproduce
* Expected Result
* Actual Result
* Severity
* Priority
* Environment
* Status

### `Screenshots/`

Stores screenshots captured during automated test execution.

Example:

```text
Screenshots/
└── login_result.png
```

The screenshot provides visual evidence of the test execution result.

### `requirements.txt`

Contains the Python dependencies required to execute the automation scripts.

Example:

```text
selenium
webdriver-manager
```

---

## ⚙️ Prerequisites

Before running the project, make sure the following are installed:

* Python 3.x
* Google Chrome
* Visual Studio Code
* Git (recommended)

Verify Python installation:

```bash
python --version
```

Verify pip:

```bash
pip --version
```

---

## 🚀 Installation & Setup

### Step 1 — Clone the Repository

```bash
git clone <YOUR-GITHUB-REPOSITORY-URL>
```

Navigate into the project:

```bash
cd QA-Test-Project-Login-Selenium
```

### Step 2 — Create a Virtual Environment

Creating a virtual environment is recommended for isolated dependency management.

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

Or install the dependencies manually:

```bash
pip install selenium webdriver-manager
```

---

## ▶️ Running the Automated Test

Run the valid login automation:

```bash
python test_login.py
```

If the optional invalid-login automation is included:

```bash
python test_invalid_login.py
```

During execution, Selenium will launch Google Chrome and perform the configured test steps automatically.

A successful execution should display a message similar to:

```text
Test Passed
```

The corresponding screenshot can then be found inside:

```text
Screenshots/login_result.png
```

---

## 🌐 WebDriver Management

This project uses **webdriver-manager** to simplify browser driver management.

Instead of manually downloading and configuring ChromeDriver, webdriver-manager automatically obtains the appropriate driver required by Selenium.

This makes the project easier to set up on different development machines.

---

## 📊 Test Case Management

Manual test cases are maintained separately from automation scripts to demonstrate a structured QA workflow.

The test case documentation follows the general process:

```text
Requirement
     ↓
Test Scenario
     ↓
Test Case
     ↓
Test Execution
     ↓
Expected vs Actual Result
     ↓
Pass / Fail
     ↓
Bug Report
```

This separation makes the testing process easier to maintain and allows manual scenarios to later be converted into automated tests.

---

## 🐞 Bug Reporting Process

Issues identified during testing are documented in `Bug_Report.xlsx`.

A typical bug lifecycle followed in this project is:

```text
Bug Identified
      ↓
Bug Reproduced
      ↓
Bug Documented
      ↓
Severity / Priority Assigned
      ↓
Developer Fix
      ↓
Retesting
      ↓
Regression Testing
      ↓
Bug Closed
```

Each reported issue contains reproducible information so that another team member can understand and verify the problem.

---

## 📸 Test Evidence

Screenshots are captured during automated test execution to provide visual evidence of the application's state.

Example:

```text
Screenshots/
└── login_result.png
```

Test evidence is useful for:

* Test result verification
* Bug investigation
* QA documentation
* Regression testing
* Demonstrating automation execution

---

## 🔐 Test Data

For security and maintainability, real credentials should **not** be committed to GitHub.

For example, avoid placing credentials directly inside source code:

```python
username = "real-email@example.com"
password = "real-password"
```

For a production-style implementation, credentials should instead be managed through environment variables or a secure test-data configuration.

Example:

```text
USERNAME=<test-user>
PASSWORD=<test-password>
```

Sensitive credentials, API keys, tokens, and private configuration files should never be committed to the repository.

---

## 📋 Example Test Scenarios

### Positive Testing

**Scenario:** Login using valid credentials.

**Expected Result:**
The user should be successfully authenticated and redirected to the appropriate page/dashboard.

### Negative Testing

**Scenario:** Login using an incorrect password.

**Expected Result:**
The application should reject the login attempt and display an appropriate error message.

### Validation Testing

**Scenario:** Submit the login form without entering required fields.

**Expected Result:**
The application should prevent submission and display appropriate validation feedback.

---

## 📈 Future Improvements

This project can be extended into a more advanced Selenium automation framework by adding:

* Page Object Model (POM)
* PyTest framework
* Parameterized test cases
* Explicit waits
* Cross-browser testing
* HTML test reports
* Allure reporting
* Logging framework
* Environment-based configuration
* Automated negative test scenarios
* Screenshot capture on failure
* Test data management
* API testing
* Database validation
* Regression test suites
* CI/CD integration using GitHub Actions
* Automated test execution on every repository update

---

## 🔄 Potential CI/CD Workflow

A future implementation can integrate Selenium tests with GitHub Actions.

The workflow could be:

```text
Developer Push
      ↓
GitHub Repository
      ↓
GitHub Actions
      ↓
Install Dependencies
      ↓
Start Test Environment
      ↓
Execute Selenium Tests
      ↓
Generate Test Report
      ↓
Upload Screenshots / Artifacts
      ↓
Pass / Fail Build
```

This would transform the project from a local Selenium test into a more complete automated QA pipeline.

---

## 💡 Key QA Concepts Demonstrated

This project demonstrates practical understanding of:

* Functional Testing
* Manual Testing
* Test Case Design
* Positive Testing
* Negative Testing
* UI Testing
* Regression Testing Concepts
* Bug Reporting
* Test Execution
* Test Evidence
* Browser Automation
* Selenium WebDriver
* Python Test Automation
* Test Data Management
* Basic QA Documentation
* Version Control with Git
* GitHub Repository Management

---

## 📚 Learning Outcomes

Through this project, the following skills are demonstrated:

### Testing Skills

* Designing structured test cases
* Identifying positive and negative scenarios
* Comparing expected and actual results
* Reporting defects clearly
* Understanding basic QA workflows

### Automation Skills

* Python-based Selenium automation
* Browser and web-element interaction
* Automated login testing
* Test result validation
* Screenshot capture
* WebDriver management

### Documentation Skills

* QA test documentation
* Bug report preparation
* Test evidence management
* Technical README documentation

---

## 👩‍💻 Author

**Aakriti
**

Aspiring Software Developer / QA Automation Engineer

This project was developed as part of practical learning and hands-on experience with software testing, Selenium automation, Python, and QA documentation.

---

## 📌 Project Status

**Status:** Completed / Learning Project

The current version focuses on fundamental login-page functional testing and Selenium automation. The project can be further expanded into a complete automated testing framework with PyTest, Page Object Model, reporting, CI/CD, and cross-browser execution.

---

## ⭐ Conclusion

The **QA Test Project — Login Page Automation with Selenium** demonstrates a complete beginner-to-intermediate QA workflow by combining manual test case design, automated browser testing, test evidence, and structured bug reporting.

The project provides a foundation for building larger automation frameworks and demonstrates practical knowledge of both **software testing principles and test automation using Python and Selenium**.
