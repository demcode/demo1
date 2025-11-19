"""
Basic setup to reuse in other snippets.
Run this once at the top of your test script, or import the driver from here.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains
import time

# Start Chrome browser (make sure chromedriver is on PATH or use webdriver.Chrome(executable_path=...))
driver = webdriver.Chrome()          # create a Chrome WebDriver instance
driver.maximize_window()             # maximize the browser window
# Example: open a page to start (replace with your URL when using)
# driver.get("https://example.com")
