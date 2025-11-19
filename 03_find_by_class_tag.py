"""
Find by class name and by tag name examples.
"""
from selenium.webdriver.common.by import By
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://example.com")

btn = driver.find_element(By.CLASS_NAME, "btn")   # first element with class "btn"
paragraphs = driver.find_elements(By.TAG_NAME, "p")  # list of all <p> elements
print("paragraph count:", len(paragraphs))

driver.quit()
