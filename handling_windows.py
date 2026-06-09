import time
from selenium import webdriver
from selenium.webdriver.common.by import By
options=webdriver.ChromeOptions()
options.add_experimental_option('detach',True)
driver=webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(10)
driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
time.sleep(3)
driver.find_element(By.LINK_TEXT,'OrangeHRM, Inc').click()
windows=driver.window_handles
parent=windows[0]
child=windows[1]
print(len(windows))

driver.switch_to.window(parent)
print(driver.title)


driver.switch_to.window(child)
print(driver.title)


for i in windows:
    driver.switch_to.window(i)

    if driver.title=='Human Resources Management Software | HRMS | OrangeHRM':
        driver.close()
