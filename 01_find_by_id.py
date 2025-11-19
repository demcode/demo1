"""
Find element by ID and print its text.
"""
from selenium.webdriver.common.by import By
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/drag_and_drop")  # example page

print(driver.page_source)

# Find single element by id
elem = driver.find_element(By.ID, "column-a")  # locate element with id="column-a"
print("text:", repr(elem.text))                 # show raw text (repr shows newlines)
print("length:", len(elem.text))                # number of characters



driver.quit()
