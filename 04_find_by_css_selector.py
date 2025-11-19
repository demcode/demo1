"""
Find elements using CSS selectors (recommended).
"""
from selenium.webdriver.common.by import By
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/drag_and_drop")

# Select both columns inside #columns container
cols = driver.find_elements(By.CSS_SELECTOR, "#columns .column")
print("found columns:", len(cols))
print("first column header (repr):", repr(cols[0].text))

driver.quit()
