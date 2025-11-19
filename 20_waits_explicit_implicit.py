"""
Implicit and explicit waits examples.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

# implicit wait: applies to all find_element calls
driver.implicitly_wait(5)  # seconds

driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")

# explicit wait: wait for a specific condition
driver.find_element(By.CSS_SELECTOR, "#start button").click()
WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "finish")))
print("Loaded text:", driver.find_element(By.ID, "finish").text)

driver.quit()
