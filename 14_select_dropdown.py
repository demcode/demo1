"""
Handling <select> dropdowns using selenium.webdriver.support.ui.Select
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_select")  # example page in iframe

# If select is inside iframe, switch first (example)
# driver.switch_to.frame("iframeResult")

select_el = Select(driver.find_element(By.TAG_NAME, "select"))  # locate <select> element
# three ways to select:
select_el.select_by_index(2)                # select 3rd option (0-based)
select_el.select_by_value("saab")           # select option where value="saab"
select_el.select_by_visible_text("Opel")    # select option by visible text

driver.quit()
