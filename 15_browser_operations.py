"""
Common browser / navigation operations.
"""
from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://example.com")      # open URL
print("current url:", driver.current_url)
print("title:", driver.title)
driver.refresh()                       # refresh page
driver.back()                          # go back in history
driver.forward()                       # go forward
driver.close()                         # close current tab/window
driver.quit()                          # close browser and session
