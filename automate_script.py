from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

# Setup Chrome Driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

try:
    # 1. Open the Laravel login page
    driver.get("http://127.0.0.1:8000/login") 
    
    # Wait for page to load
    time.sleep(2) 

    # 2. Fill email and password with random values
    # NOTE: If your inspect showed name="username", change "email" below to "username"
    email_input = driver.find_element(By.NAME, "email_address") 
    password_input = driver.find_element(By.NAME, "password") 

    email_input.send_keys("random_user@test.com")
    password_input.send_keys("RandomPass123")

    print("Fields filled successfully.")
    
    # 3. Pause so you can see it happened
    time.sleep(5) 

finally:
    # 4. Exit
    driver.quit()