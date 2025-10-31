QA Test Project - Login Page (Selenium)

Author: Aakriti (Simba)

Objective:
Perform functional testing of a sample login page using manual and automated approaches.

Tools/Tech:
- Python 3.x
- Selenium
- webdriver-manager (auto ChromeDriver)
- Google Chrome
- Excel / Google Sheets (Test Cases & Bugs)

Files:
- test_login.py         : Selenium script that automates "Valid Login" and saves screenshot.
- Test_Cases.xlsx       : Manual test cases for login scenarios (valid/invalid).
- Bug_Report.xlsx       : Logged issues (UI/performance) with reproduction steps.
- Screenshots/          : Contains login_result.png proof of test run.
- README.txt            : This document.

How to run:
1. Open project folder in VS Code.
2. Install dependencies: `pip install selenium webdriver-manager`
3. Run: `python test_login.py`
4. Check terminal output for "Test Passed" and view `Screenshots/login_result.png`.

Notes:
- webdriver-manager automatically downloads the appropriate ChromeDriver; manual download not required.
- If you want to run invalid test case too, use `test_invalid_login.py` (optional, included if present).
