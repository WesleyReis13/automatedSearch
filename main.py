from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Edge()

driver.get("https://www.bing.com/")

title = driver.title

driver.implicitly_wait(0.5)

search_box = driver.find_element(by=By.NAME, value="q")



search_box.send_keys("Selenium")
search_box.submit()

time.sleep(10)
driver.quit()
