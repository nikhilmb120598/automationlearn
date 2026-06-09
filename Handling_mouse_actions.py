import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains,Keys
options=webdriver.ChromeOptions()
options.add_experimental_option('detach',True)
driver=webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(10)

# Mouse hover action -Move to element
# ..........................................

# driver.get('https://www.ebay.com/')
# mouse=driver.find_element(By.XPATH,"//a[text()='Electronics']")
# actions=driver.find_element(By.XPATH,"//a[text()='Apple']")
# act=ActionChains(driver)
# act.move_to_element(mouse).perform()
# act.move_to_element(actions).click().perform()


# right click
# .......................

# searchbox=driver.find_element(By.ID,"gh-ac")
# act.context_click(searchbox).perform()

# drag and drop
# ....................

# driver.get("https://testautomationpractice.blogspot.com/")
# act=ActionChains(driver)
# draging=driver.find_element(By.ID,"draggable")
# droping=driver.find_element(By.ID,"droppable")
# act.drag_and_drop(draging,droping).perform()


# for slider operation
# ............................
# driver.get("https://testautomationpractice.blogspot.com/")

# act=ActionChains(driver)
# minmum=driver.find_element(By.XPATH,"//span[@class='ui-slider-handle ui-corner-all ui-state-default']")
# maximum=driver.find_element(By.XPATH,"//span[@class='ui-slider-handle ui-corner-all ui-state-default'][2]")
# print(minmum.location)
# print(maximum.location)

# act.drag_and_drop_by_offset(minmum,90,0).perform()
# act.drag_and_drop_by_offset(maximum,50,0).perform()

# print(minmum.location)
# print(maximum.location)


# Scrolling operation
# .............................................
# driver.get("https://testautomationpractice.blogspot.com/")
# scrolling=driver.find_element(By.XPATH,"//label[text()='Real Me']")
# act=ActionChains(driver)
# act.scroll_to_element(scrolling).perform()
# time.sleep(5)
# driver.close()

# driver.execute_script("window.scrollBy(0,3000)")
# time.sleep(3)
# driver.execute_script("window.scrollBy(0,-document.body.scrollHeight)")
# time.sleep(3)
# driver.close()




# Key board actions 
# ................................
driver.get("https://testautomationpractice.blogspot.com/")
name=driver.find_element(By.ID,"name")
mail=driver.find_element(By.ID,"email")
name.send_keys("Nikhil MB")
act=ActionChains(driver)
act.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
act.key_down(Keys.CONTROL).send_keys("c").key_up(Keys.CONTROL).perform()
act.send_keys(Keys.TAB).perform()
act.key_down(Keys.CONTROL).send_keys("v").key_up(Keys.CONTROL).perform()
act.send_keys(Keys.ENTER).perform()





