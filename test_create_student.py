from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

print("Starting Create Student Automation...")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

try:
    driver.get("https://petstore.swagger.io/")

    wait = WebDriverWait(driver, 15)

    print("Swagger Website Opened")

    # Wait for page title
    wait.until(EC.title_contains("Swagger"))

    print("Page Title :", driver.title)
    print("Current URL :", driver.current_url)

    # Screenshot
    driver.save_screenshot("CreateStudent_HomePage.png")
    print("Screenshot Saved Successfully")

    time.sleep(3)

except Exception as e:
    print("Error :", e)

finally:
    driver.quit()
    print("Browser Closed")