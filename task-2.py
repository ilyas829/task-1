import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

iteration = 10
time = []

driver = webdriver.Chrome()


for i in range(iteration):
    driver.get("https://mathup.com/games/crossbit?mode=championship")
    element_0 = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//*[@id='__next']/div[1]/div/div[1]/div/div/div[3]/div[1]/div[2]/div/div[2]/div[1]")))
    driver.find_element(By.XPATH, "//*[@id='__next']/div[1]/div/div[1]/div/div/div[3]/div[1]/div[2]/div/div[2]/div[1]").click()  
    
    element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//*[@id='__next']/div[1]/div/div[1]/div/div/div[4]/div/div[1]/div[2]/div[1]/div[2]/div[1]"))) 
    
    element_2 = driver.find_element(By.XPATH, "//*[@id='__next']/div[1]/div/div[1]/div/div/div[4]/div/div[1]/div[2]/div[1]/div[2]/div[2]") 
    difficulty = element_2.text
    print(f"Iteration {i+1}: Difficulty Level - {difficulty}")
    # driver.quit()
    

driver.quit()