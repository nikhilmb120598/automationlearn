# from selenium import webdriver
# from selenium.webdriver.common. by import By
# options=webdriver.ChromeOptions()
# options.add_experimental_option('detach',True)
# driver=webdriver.Chrome(options=options)
# driver.implicitly_wait(10)
# driver.maximize_window()
# driver.get('https://testautomationpractice.blogspot.com/')

# # Selecting the single checkbox
# # ...................................

# # driver.find_element(By.XPATH,"//input[@type='checkbox' and contains(@value,'sunday')]").click()

# # SElecting tha all checkboxes
# # ..................................

# # workdays=driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@value,'day')]")
# # for checkbox in workdays:
# #     checkbox.click() 
# # print(len(workdays))


# # selecting the last 2 checkboxes
# # ......................................

# # workdays=driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@value,'day')]")
# # for i in range(len(workdays)-2,len(workdays)):
# #     workdays[i].click()

# # selecting the first 2 checkboxes
# # ......................................

# workdays=driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@value,'day')]")
# # for i in range(len(workdays)):
# #     if i<2:
# #      workdays[i].click()
# for i in range(0,2):
#     workdays[i].click()



# .........................................................................................................................................................



# from selenium import webdriver
# from selenium.webdriver.common. by import By
# options=webdriver.ChromeOptions()
# options.add_experimental_option('detach',True)
# driver=webdriver.Chrome(options=options)
# driver.maximize_window()
# driver.get("https://testautomationpractice.blogspot.com/")

# selecting single checkbox
# ...................................

# x=driver.find_element(By.XPATH,"//input[@type='checkbox' and contains(@value,'tuesday')]")
# x.click()
# print(x.is_enabled())

# driver.close()

# selecting all checkboxes

# weeks=driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@value,'day')]")
# for checkbox in weeks:
#     checkbox.click()

# selecting last 2 checkboxes
# ..............................
# for i in range(len(weeks)-2,len(weeks)):
#     weeks[i].click()

# driver.close()


# selecting first 2 checkboxes
# ...................................

# for i in range(0,2):
#     weeks[i].click()
# ...........................................................................................................



# practice programs



import time
from selenium import webdriver
from selenium.webdriver.common.by import By
options=webdriver.ChromeOptions()
options.add_experimental_option('detach',True)
driver=webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(10)
driver.get("https://testautomationpractice.blogspot.com/")
driver.find_element(By.XPATH,"//input[contains(@value,'sunday')]").click()

weeks=driver.find_elements(By.XPATH,"//input[contains(@value,'day')]")
# print(weeks)
for w in weeks:
    w.click()
time.sleep(3)
radio=driver.find_element(By.XPATH,"//input[@value='male']")
radio.click()
time.sleep(3)
nik=radio.is_selected()
print(nik)
driver.close()

