from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import random
import schedule


def automatized_search():
    print("Iniciando automação...")
    options = webdriver.EdgeOptions()

    options.add_argument("--disable-blink-features=AutomationControlled")
    #options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Edge(options=options)



    search_queries = [
        "Need for speed", "Xbox", "Playstation", 
        "Nintendo", "Dragon ball", "007 goldeneye",
        "Perfect Dark", "Clair obscur", "Sin and Punishment", "Final Fantasy", "Atletico MG", "Halo 3"
    ]

    try:
        for query in search_queries:

            print(f"Pesquisando: {query}")

            driver.get("https://www.bing.com")

            time.sleep(random.uniform(2,5))
            
            search_box = driver.find_element(by=By.NAME, value="q")

            
            for letra in query:
                #search_box.clear()
                search_box.send_keys(letra)
                time.sleep(random.uniform(0.05, 0.2))
        
            search_box.send_keys(Keys.RETURN)

            print(f"Pesquisa enviada: {query}")
            
            time.sleep(random.uniform(8,20))


    finally:
        print("Fechando navegador...")    
        driver.quit()

schedule.every().day.at("11:32").do(automatized_search)
#schedule.every(10).seconds.do(automatized_search)

while True:
    schedule.run_pending()
    time.sleep(1)