from selenium import webdriver
from selenium.webdriver.common.by import By
options=webdriver.ChromeOptions()
from selenium.webdriver.support.wait import WebDriverWait
options.add_experimental_option('detach',True)
driver=webdriver.Chrome(options=options)
nik= WebDriverWait(driver,10)

