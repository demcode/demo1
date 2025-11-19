"""
Basic drag and drop using ActionChains.
Note: some JS libraries on sites may prevent this from working; a JS workaround may be needed.
"""
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver import ActionChains
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/drag_and_drop")

# locate source and target by id
source = driver.find_element(By.ID, "column-a")
target = driver.find_element(By.ID, "column-b")

actions = ActionChains(driver)
actions.drag_and_drop(source, target).perform()  # drag source onto target

# small wait to observe visually (not for production)
time.sleep(2)
driver.quit()
