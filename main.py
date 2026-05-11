from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import random

options = webdriver.EdgeOptions()

options.add_argument("--disable-blink-features=AutomationControlled")

driver = webdriver.Edge(options=options)



search_queries = [
    "Need for speed", "Xbox", "Playstation", 
    "Nintendo", "Dragon ball", "007 goldeneye",
    "Perfect Dark", "Clair obscur", "Sin and Punishment", "Final Fantasy"
]

try:
    for query in search_queries:

        driver.get("https://www.bing.com")

        time.sleep(random.uniform(2,5))
        
        search_box = driver.find_element(by=By.NAME, value="q")

        #digita como humano
        for letra in query:
            #search_box.clear()
            search_box.send_keys(letra)
            time.sleep(random.uniform(0.05, 0.2))
    
        search_box.send_keys(Keys.RETURN)


        #Espera aleatoria
        time.sleep(random.uniform(8,20))


finally:    
    driver.quit()
