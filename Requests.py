# import requests


# from selenium import webdriver
# from selenium.webdriver.common.by import By
# options=webdriver.ChromeOptions()
# options.add_experimental_option('detach', True)
# driver=webdriver.Chrome(options=options)
# driver.maximize_window()
# driver.implicitly_wait(10)
# driver.get('https://testautomationpractice.blogspot.com/')
# all_links=driver.find_elements(By.TAG_NAME,'a')
# print(len(all_links))

# for links in all_links:
#     print(links.text)
#     url=links.get_attribute('href')
#     try:
#      response=requests.head(url)
#     except:
#        None
#     if response.status_code>=400:
#         print(url, "  is the bad links")
#     else:
#         print(url, " is valid link")


# driver.close()


# .........................................................................................................................................
from selenium import webdriver
from selenium.webdriver.common.by import By
import requests
options=webdriver.ChromeOptions()
options.add_experimental_option('detach',True)
driver=webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(10)
driver.get("https://testautomationpractice.blogspot.com/")
links=driver.find_elements(By.XPATH,"//a")
for i in links:
    url=i.get_attribute("href")
    # print(i.text)
   
    try:
         response=requests.head(url)
        
    except:
        None

    if response.status_code>=400:
        print(url,"bad links")
    else:
        print(url,"valid links")