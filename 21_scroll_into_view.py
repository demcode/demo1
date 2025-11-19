"""
Scroll an element into view before interacting.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://example.com/long-page")

el = driver.find_element(By.CSS_SELECTOR, ".target")
# scroll the element into view using JS
driver.execute_script("arguments[0].scrollIntoView({behavior:'smooth', block:'center'});", el)
el.click()

driver.quit()
