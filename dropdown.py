# from selenium import webdriver
# from selenium.webdriver.common. by import By
# from selenium.webdriver.support.select import Select
# options=webdriver.ChromeOptions()
# options.add_experimental_option('detach',True)
# driver=webdriver.Chrome(options=options)
# driver.maximize_window()
# driver.implicitly_wait(10)
# driver.get('https://testautomationpractice.blogspot.com/')
# optns=Select(driver.find_element(By.XPATH,'//select[@id="country"]'))
# print(optns.options)
# print(len(optns.options))
# optns.select_by_visible_text('Germany')
# optns.select_by_value("uk")
# optns.select_by_index(9)
# for i in optns.options:
#     print(i.text)





# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.select import Select
# options=webdriver.ChromeOptions()
# options.add_experimental_option('detach',True)
# driver=webdriver.Chrome(options=options)
# driver.maximize_window()
# driver.implicitly_wait(10)
# driver.get('https://testautomationpractice.blogspot.com/')
# dropdown=Select(driver.find_element(By.XPATH,"//select[@id='country']"))
# print(dropdown.options)
# print(len(dropdown.options))
# dropdown.select_by_value('usa')
# dropdown.select_by_index(6)
# dropdown.select_by_visible_text('Australia')

# ...............................................................................................................

# Practice program
# .........................................
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
options=webdriver.ChromeOptions()
options.add_experimental_option('detach',True)
driver=webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(10)
driver.get("https://testautomationpractice.blogspot.com/")
dropdown=Select(driver.find_element(By.XPATH,"//select[@id='country']"))
# dropdown.select_by_visible_text("United States")
# time.sleep(3)
# dropdown.select_by_index(5)
# time.sleep(3)
# dropdown.select_by_value("canada")
# time.sleep(3)
# print(dropdown.options)
for drop in dropdown.options:
    drop.click()
    time.sleep(3)


animals=Select(driver.find_element(By.XPATH,"//select[@id='animals']"))
animals.select_by_visible_text("Cat")
time.sleep(3)
for animal in animals.options:
    animal.click()
    time.sleep(3)
driver.close()