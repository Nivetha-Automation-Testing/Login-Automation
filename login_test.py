from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

# Open Website
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

driver.maximize_window()

time.sleep(3)

# Enter Username
driver.find_element(By.NAME, "username").send_keys("Admin")

# Enter Password
driver.find_element(By.NAME, "password").send_keys("admin123")

# Click Login
driver.find_element(By.XPATH, "//button[@type='submit']").click()

time.sleep(5)

print("Login Successful")

driver.quit()