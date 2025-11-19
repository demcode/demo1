"""
Type into inputs and submit a form.
"""
from selenium.webdriver.common.by import By
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://example.com/login")

username = driver.find_element(By.ID, "username")
password = driver.find_element(By.ID, "password")

username.clear()
username.send_keys("demo_user")
password.clear()
password.send_keys("secret_pass")

# submit via pressing ENTER on a field (send_keys) or using form.submit()
from selenium.webdriver.common.keys import Keys
password.send_keys(Keys.RETURN)  # submit form by sending Enter to password field

driver.quit()
