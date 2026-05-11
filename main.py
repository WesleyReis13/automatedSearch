from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()



search_queries = [
    "Need for speed", "Xbox", "Playstation", 
    "Nintendo", "Dragon ball", "007 goldeneye",
    "Perfect Dark", "Clair obscur", "Sin and Punishment", "Final fanatsy"
]

try:
    for query in search_queries:

        driver.get("https://www.google.com")

        title = driver.title

        driver.implicitly_wait(0.5)

        search_box = driver.find_element(by=By.NAME, value="q")
        search_box.clear()
        search_box.send_keys(query)
        search_box.send_keys(Keys.RETURN)

        time.sleep(20)

finally:    
    driver.quit()
