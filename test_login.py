# ----------------------------------------
# QA PROJECT - LOGIN FUNCTIONALITY TEST
# Author: Aakriti
# ----------------------------------------

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
import datetime

# Setup Chrome options (optional but good practice)
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("--disable-notifications")

# Initialize the Chrome driver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)

# Go to test website
driver.get("https://practicetestautomation.com/practice-test-login/")
time.sleep(2)  # small wait to ensure page loads fully

# ---- TEST CASE: VALID LOGIN ----
try:
    print("Starting Valid Login Test...")

    # Enter username and password
    driver.find_element(By.ID, "username").send_keys("student")
    driver.find_element(By.ID, "password").send_keys("Password123")
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)  # wait for page to load

    # Validate successful login
    current_url = driver.current_url
    if "practicetestautomation.com/logged-in-successfully/" in current_url:
        print("✅ Test Passed: Login successful!")
    else:
        print("❌ Test Failed: Login not successful.")

    # Take screenshot with timestamp
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_path = f"Screenshots/login_result_{timestamp}.png"
    driver.save_screenshot(screenshot_path)
    print(f"📸 Screenshot saved as: {screenshot_path}")

except Exception as e:
    print(f"⚠️ Error occurred during test: {e}")

finally:
    driver.quit()
    print("🧹 Browser closed. Test execution completed.")
