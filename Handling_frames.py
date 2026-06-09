# from selenium import webdriver
# from selenium.webdriver.common.by import By
# options=webdriver.ChromeOptions()
# options.add_experimental_option('detach', True)
# driver=webdriver.Chrome(options=options)
# driver.maximize_window()
# driver.implicitly_wait(10)
# driver.get('https://demo.automationtesting.in/Frames.html')
# driver.switch_to.frame('singleframe')
# driver.find_element(By.XPATH,'/html/body/section/div/div/div/input').send_keys('nikhil')

# multiple frmaes
# ......................
# driver.switch_to.default_content()
# driver.find_element(By.LINK_TEXT,'Iframe with in an Iframe').click()
# outerframe=driver.find_element(By.XPATH,'//iframe[@src="MultipleFrames.html"]')
# driver.switch_to.frame(outerframe)
# innerframe=driver.find_element(By.XPATH,"//iframe[@src='SingleFrame.html']")
# driver.switch_to.frame(innerframe)
# driver.find_element(By.XPATH,"/html/body/section/div/div/div/input").send_keys('nikhil')


# .............................................................................................................


# from selenium import webdriver
# from selenium.webdriver.common.by import By
# options=webdriver.ChromeOptions()
# options.add_experimental_option('detach',True)
# driver=webdriver.Chrome(options=options)
# driver.maximize_window()
# driver.implicitly_wait(10)
# driver.get('https://practice.expandtesting.com/iframe?utm_source=chatgpt.com')
# # frames=driver.find_element(By.XPATH,'//iframe[@id="email-subscribe"]')
# driver.switch_to.frame('email-subscribe')
# driver.find_element(By.XPATH,'//input[@type="email"]').send_keys('hii@gmail.com')




# .........................................................................................................

# practice programs
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
driver=webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(10)
driver.get("https://demo.automationtesting.in/Frames.html")
time.sleep(3)
# fram=driver.find_element(By.XPATH,'//iframe[@src="SingleFrame.html"]')
# driver.switch_to.frame(fram)
# driver.find_element(By.XPATH,'//input[@type="text"]').send_keys("hii nikhil")
# driver.switch_to.default_content()
# driver.close()


# Multiple frame use
driver.find_element(By.LINK_TEXT,"Iframe with in an Iframe").click()
outerframe=driver.find_element(By.XPATH,"//iframe[@src='MultipleFrames.html']")
driver.switch_to.frame(outerframe)
innerframe=driver.find_element(By.XPATH,"//iframe[@src='SingleFrame.html']")
driver.switch_to.frame(innerframe)
driver.find_element(By.XPATH,"//input[@type='text']").send_keys("nikhil")

driver.close()



