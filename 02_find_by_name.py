"""
Find element by NAME and send keys.
"""
from selenium.webdriver.common.by import By
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://example.com/login")  # replace with actual page with form

input_el = driver.find_element(By.NAME, "username")  # locate by name attribute
input_el.clear()                # clear any existing text
input_el.send_keys("my_user")   # type text into the input

driver.quit()
