"""
Handle multiple windows and tabs.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://example.com")

# open new tab (selenium 4)
driver.switch_to.new_window('tab')    # create a new tab
driver.get("https://example.com/about")

# list handles
handles = driver.window_handles
print("handles:", handles)

# switch back to first window
driver.switch_to.window(handles[0])

driver.quit()
