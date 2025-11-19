"""
Execute JavaScript in the browser using execute_script.
"""
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://example.com")

# synchronous JS: return document title
title = driver.execute_script("return document.title;")
print("page title (from JS):", title)

# scroll to bottom
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

driver.quit()
