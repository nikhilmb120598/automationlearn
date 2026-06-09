# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# options=webdriver.ChromeOptions()
# options.add_experimental_option('detach',True)
# driver=webdriver.Chrome(options=options)
# driver.maximize_window()
# driver.implicitly_wait(10)
# driver.get("https://the-internet.herokuapp.com/javascript_alerts")
# driver.find_element(By.XPATH,'//button[normalize-space()="Click for JS Prompt"]').click()
# x=driver.switch_to.alert
# time.sleep(4)
# x.send_keys('hii')
# time.sleep(4)
# x.accept()
# y=driver.find_element(By.ID,'result')
# print(y.text)
# if y.text=="hii":
#     print('entered value is perfect')




# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# options=webdriver.ChromeOptions()
# options.add_experimental_option('detach',True)
# driver=webdriver.Chrome(options=options)
# driver.maximize_window()
# driver.implicitly_wait(10)
# driver.get("https://admin:admin@the-internet.herokuapp.com/basic_auth")

# .............................................................................................................
# Practice program
# ...............................
# from selenium import webdriver
# import time
# from selenium.webdriver.common.by import By
# options=webdriver.ChromeOptions()
# options.add_experimental_option('detach',True)
# driver=webdriver.Chrome(options=options)
# driver.maximize_window()
# driver.implicitly_wait(10)
# driver.get("https://the-internet.herokuapp.com/javascript_alerts")
# driver.find_element(By.XPATH,"//button[text()='Click for JS Alert']").click()
# n=driver.switch_to.alert
# n.accept()

# time.sleep(3)

# driver.find_element(By.XPATH,"//button[text()='Click for JS Confirm']").click()
# time.sleep(3)
# p=driver.switch_to.alert
# p.dismiss()
# time.sleep(3)

# driver.find_element(By.XPATH,"//button[text()='Click for JS Prompt']").click()
# a=driver.switch_to.alert
# time.sleep(3)
# a.send_keys("hii")
# time.sleep(3)
# a.accept()
# time.sleep(3)
# check=driver.find_element(By.ID,"result")
# print(check.text)
# if check.text=="You entered: hii":
#     print("success")








# driver.close()