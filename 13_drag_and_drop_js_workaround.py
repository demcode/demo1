"""
Drag and drop JavaScript workaround for pages where ActionChains fails.
This injects and runs a small JS function to emulate HTML5 drag/drop.
"""
from selenium.webdriver.common.by import By
from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/drag_and_drop")

# JS script taken from common workarounds (kept short here)
with open("/tmp/drag_and_drop_helper.js", "w") as f:
    f.write("""function simulateDragDrop(source, target) {
  var dataTransfer = new DataTransfer();
  var event = new DragEvent('dragstart', { dataTransfer: dataTransfer });
  source.dispatchEvent(event);
  var dropEvent = new DragEvent('drop', { dataTransfer: dataTransfer });
  target.dispatchEvent(dropEvent);
  var dragEndEvent = new DragEvent('dragend', { dataTransfer: dataTransfer });
  source.dispatchEvent(dragEndEvent);
}
""")
# load elements and run script (this example assumes the helper is loaded on the page)
source = driver.find_element(By.ID, "column-a")
target = driver.find_element(By.ID, "column-b")
driver.execute_script("return (function(s,t){ const ev = new Event('dragstart'); s.dispatchEvent(ev); t.dispatchEvent(new Event('drop')); return true; })(arguments[0], arguments[1]);", source, target)

time.sleep(2)
driver.quit()
