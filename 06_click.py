"""
Click an element.
"""
from selenium.webdriver.common.by import By
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://example.com")

btn = driver.find_element(By.CSS_SELECTOR, ".submit")  # locate button
btn.click()  # performs a click like user

driver.quit()
