from selenium import webdriver
from selenium.webdriver.common.by import By
options=webdriver.ChromeOptions()
options.add_experimental_option('detach',True)
driver=webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(10)
driver.get("https://testautomationpractice.blogspot.com/")
radio_button=driver.find_elements(By.XPATH,"//input[@type='radio']")
for r in radio_button:
   value=r.get_attribute("value")
   if value=="male":
      r.click()
      print(r.is_selected())

