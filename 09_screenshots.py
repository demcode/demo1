"""
Take full-page or element screenshot.
"""
from selenium.webdriver.common.by import By
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://www.instagram.com/")

# full page screenshot (png file)
driver.save_screenshot("page.png")

# element screenshot
el = driver.find_element(By.CSS_SELECTOR, "img.logo")
el.screenshot("logo.png")

driver.quit()
