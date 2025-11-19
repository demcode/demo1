"""
Switching into and out of frames/iframes.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/iframe")

# switch into iframe by id or name
driver.switch_to.frame("mce_0_ifr")

# now find an element inside the iframe
body = driver.find_element(By.TAG_NAME, "body")
print("iframe body text repr:", repr(body.text))

# go back to top-level context
driver.switch_to.default_content()

driver.quit()
