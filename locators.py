# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.common.by import By


# chrome_options = Options()
# chrome_options.add_experimental_option("detach", True)  # Keeps browser open

# driver = webdriver.Chrome(options=chrome_options)
# driver.maximize_window()
# driver.get("http://sdapps-sd-tp7:8000/monitor/")
# driver.find_element(By.ID,"email").send_keys("nikhil.m.b@sandisk.com")
# driver.find_element(By.ID,"password").send_keys("7813034902@MB")
# driver.find_element(By.CSS_SELECTOR,"button[type='submit']").click()
# driver.find_element(By.XPATH,"//button[text()='Go to Tool']").click()
# driver.implicitly_wait(5)
# # driver.find_element(By.XPATH,"//button[@id='refreshBtn']").click()
# try:
# #  driver.find_element(By.XPATH,"/html/body/div[1]/div[1]/button[1]").click()
#  driver.find_element(By.XPATH,"//button[@id='refreshBtn']").click()
# except:
#  print("unable to click on refresh button")

# # /HTML/BODY/DIV[1]/DIV[1]/DIV[1]/DIV[2]/DIV[1]/DIV[2]/DIV[1]/DIV[1]/DIV[1]/FORM/DIV[1]/DIV[8]
# # /html/body/div[1]/div[1]/div[1]/div[2]/div/div[2]/div/div/div[1]/form/div[1]/div[1]/div[1]/div[1]/div/div[1]/input
# # /html/body/div[1]/div[1]/div[1]/div[2]/div/div[2]/div/div/div[1]/form/div[1]/div[1]/div[1]/div[1]/div/div[1]/input



                            #   Practice progrm
# ...........................................................................................................................................................
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
options=webdriver.ChromeOptions()
options.add_experimental_option('detach',True)
driver=webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(10)
driver.get("https://testautomationpractice.blogspot.com/")
driver.find_element(By.ID,"name").send_keys("Nikhil MB")
# driver.find_element(By.NAME,"")
classes=driver.find_elements(By.CLASS_NAME,"form-control")
classes[1].send_keys("nikhil@gmail.com")
phn=driver.find_elements(By.TAG_NAME,"input")
phn[2].send_keys("7813034902")
driver.find_element(By.LINK_TEXT,"Online Trainings").click()
driver.find_element(By.PARTIAL_LINK_TEXT,"SDET").click()
driver.back()
driver.back()
driver.find_element(By.XPATH,"//input[@class='wikipedia-search-input']").send_keys('nikhil')
driver.find_element(By.XPATH,"/html/body/div[4]/div[2]/div[2]/div[2]/div[2]/div[2]/div[2]/div[1]/div[4]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/textarea").send_keys("Nikhil MB s/o basavarajappa MH, arabilachi(p),bhadravati(tq),shivamogga(d)")
# driver.find_element(By.XPATH("//input[@id='Wikipedia1_wikipedia-search-input']")).send_keys("hii")
driver.find_element(By.CSS_SELECTOR,"input#input1").send_keys("my name")
driver.find_element(By.CSS_SELECTOR,"button.rectangular-button").click()
driver.find_element(By.CSS_SELECTOR,"input[name='input2']").send_keys("nikhil")
driver.find_element(By.CSS_SELECTOR,"input.input-field[id='input3']").send_keys("hii")

time.sleep(5)
driver.close()