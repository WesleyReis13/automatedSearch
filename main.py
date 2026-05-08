from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Edge()

driver.get("https://www.bing.com/")

title = driver.title

driver.implicitly_wait(0.5)

search_box = driver.find_element(by=By.NAME, value="q")
submit_button = driver.find_element(by=By.ID, value="sb_form")

search_box.send_keys("Selenium")
search_box.submit()

#submit_button.click()

#message = driver.find_element(by=By.ID, value="message")
#text = message.text
time.sleep(10)
driver.quit()
