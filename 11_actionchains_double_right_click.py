"""
Double click and right click (context click) examples.
"""
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver import ActionChains
import time
driver = webdriver.Chrome()
driver.get("https://swisnl.github.io/jQuery-contextMenu/demo.html")  # demo page for context menu
time.sleep(3)
target = driver.find_element(By.CSS_SELECTOR, "span.context-menu-one")
actions = ActionChains(driver)
actions.double_click(target).perform()
time.sleep(2)   # double click on element
actions.context_click(target).perform()  # right-click (context menu)
time.sleep(4)
driver.quit()
