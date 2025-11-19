"""
ActionChains example: hover then click.
"""
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver import ActionChains
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/dropdown")

actions = ActionChains(driver)                         # create ActionChains object
menu = driver.find_element(By.CSS_SELECTOR, "#dropdown")   # find target element
actions.move_to_element(menu).click().perform()        # move mouse to element and click

time.sleep(4)
driver.quit()
