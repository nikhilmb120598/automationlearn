from selenium import webdriver
from selenium.webdriver.common.by import By

opt=webdriver.ChromeOptions()
opt.add_experimental_option('detach',True)
driver=webdriver.Chrome(options=opt)
driver.maximize_window()
driver.get('https://chatgpt.com/c/69004f26-984c-8324-814f-e3ad22ef0583')
