from selenium import webdriver
from selenium.webdriver.common.by import By
import time
options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
driver=webdriver.Chrome(options=options)
driver.get("https://www.facebook.com/")
driver.maximize_window()
time.sleep(10)
# driver.find_element(By.XPATH,"//input[@id='email' and @data-testid='royal-email']").send_keys("abcd")
# driver.find_element(By.XPATH,"//input[@id='pass' or @class-='inputtext _55r1 _6luy _9npi']").send_keys("nikhil")
# driver.find_element(By.XPATH,"//button[contains(@name,'login')]").click()
# driver.find_element(By.XPATH,"//button[starts-with(@name,'log')]").click()
driver.find_element(By.PARTIAL_LINK_TEXT,'Forgotten').click()
