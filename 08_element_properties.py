"""
Common element properties and methods.
"""
from selenium.webdriver.common.by import By
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/drag_and_drop")

elem = driver.find_element(By.CSS_SELECTOR, "div#columns")

print("text:", elem.text)                      # visible text
print("href attribute:", elem.get_attribute("href"))  # attribute value
print("tag:", elem.tag_name)                   # tag name
print("size:", elem.size)                      # width & height
print("rect:", elem.rect)                      # location + size
print("is displayed:", elem.is_displayed())    # visible?
print("is enabled:", elem.is_enabled())        # enabled?
print("is selected:", elem.is_selected())      # useful for checkboxes/radios

driver.quit()
