"""
Working with JavaScript alerts, prompts, and confirms.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/javascript_alerts")  # demo page

# click button that triggers alert
driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()
WebDriverWait(driver, 5).until(EC.alert_is_present())  # wait until alert present

alert = driver.switch_to.alert
print("alert text:", alert.text)
alert.accept()  # click OK

driver.quit()
