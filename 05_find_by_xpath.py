"""
Find using XPath.
"""
from selenium.webdriver.common.by import By
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://example.com")

# locate an anchor with exact link text using XPath
elem = driver.find_element(By.XPATH, "//a[text()='Next']")
print(elem.get_attribute("href"))

driver.quit()
