import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

iteration = 10
loading_time = []

driver = webdriver.Chrome()


for i in range(iteration):
    driver.get("https://mathup.com/games/crossbit?mode=daily_challenge")
    start_time = time.time()
    element_0 = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//*[@id='__next']/div[1]/div/div[1]/div/div/div[3]/div[1]/div[2]/div/div[2]/div[1]")))
    
    end_time = time.time()
    load_time = end_time - start_time
    loading_time.append(load_time)
    
    Average_load_time = sum(loading_time) / len(loading_time)
    print(f"Iteration {i+1}: Page Load Time - {load_time:.2f}")
  
        
print(f"Average Page Load Time over {iteration} iterations: {Average_load_time:.2f}")

driver.quit()