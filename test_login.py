from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import traceback

print("Program Started")

try:
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

    driver.maximize_window()

    driver.get("https://petstore.swagger.io/")

    print("Website Opened Successfully")

    input("Press Enter to close browser...")

    driver.quit()

except Exception as e:
    print("\nERROR OCCURRED:\n")
    traceback.print_exc()

input("\nPress Enter to Exit...")