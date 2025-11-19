"""
Difference between close() and quit().
"""
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://example.com")

# close current tab/window only
driver.close()

# quit ends session and closes all windows
driver.quit()
