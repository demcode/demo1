"""
File upload example (type file path into input[type=file]).
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
import os

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/upload")

file_input = driver.find_element(By.ID, "file-upload")
# provide absolute path to file you want to upload
file_input.send_keys(os.path.abspath("sample_upload.txt"))

driver.find_element(By.ID, "file-submit").click()

driver.quit()
