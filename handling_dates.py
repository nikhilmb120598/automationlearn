from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
options=webdriver.ChromeOptions()
options.add_experimental_option('detach',True)
driver=webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(10)

# By using send keys methods
# .............................................
# driver.get('https://testautomationpractice.blogspot.com/')
# driver.find_element(By.XPATH,"//input[@id='datepicker']").send_keys("12/20/2026")

# By using buttons
# ......................

# driver.get("https://jqueryui.com/datepicker/")
# switch=driver.find_element(By.XPATH,"//iframe[@src='/resources/demos/datepicker/default.html']")
# driver.switch_to.frame(switch)
# driver.find_element(By.XPATH,"//input[@id='datepicker']").click()
# yr='2023'
# mnth="March"
# day='27'
# while True:
#     mon=driver.find_element(By.XPATH,"//span[@class='ui-datepicker-month']")
#     year=driver.find_element(By.XPATH,"//span[@class='ui-datepicker-year']")
#     if mon.text==mnth and year.text==yr:
#         break
#     else:
#         # driver.find_element(By.XPATH,"//span[@class='ui-icon ui-icon-circle-triangle-e']").click()
#         driver.find_element(By.XPATH,"//span[@class='ui-icon ui-icon-circle-triangle-w']").click()

# date=driver.find_elements(By.XPATH,"//td/a")
# for d in date:
#     if d.text==day:
#         d.click()


# By using select class
# ..............................................

# driver.get('https://testautomationpractice.blogspot.com/')
# driver.find_element(By.XPATH,"//input[@name='SelectedDate']").click()
# month=Select(driver.find_element(By.XPATH,"//select[@class='ui-datepicker-month']"))
# month.select_by_visible_text('May')
# year=Select(driver.find_element(By.XPATH,"//select[@class='ui-datepicker-year']"))
# year.select_by_visible_text('2017')

# days=driver.find_elements(By.XPATH,"//td/a")
# for d in days:
#     if d.text=='25':
#         d.click()
# # driver.close()








# Repeating the code for the understand
# ........................................................................................................................................

# by using sendkeys method

# driver.get("https://jqueryui.com/datepicker/")
# framehandle=driver.find_element(By.XPATH,"//iframe[@src='/resources/demos/datepicker/default.html']")
# driver.switch_to.frame(framehandle)
# driver.find_element(By.XPATH,"//input[@id='datepicker']").send_keys('09/23/2026')


# by using buttons
# ...........................................................................................


# driver.get("https://jqueryui.com/datepicker/")
# framehandle=driver.find_element(By.XPATH,"//iframe[@src='/resources/demos/datepicker/default.html']")
# driver.switch_to.frame(framehandle)
# driver.find_element(By.XPATH,"//input[@id='datepicker']").click()
# year='2024'
# month='September'
# day='30'
# while True:
#     mnth=driver.find_element(By.XPATH,"//span[@class='ui-datepicker-month']")
#     yr=driver.find_element(By.XPATH,"//span[@class='ui-datepicker-year']")
#     if yr.text==year and mnth.text==month:
#         break
#     else:
#         driver.find_element(By.XPATH,"//span[@class='ui-icon ui-icon-circle-triangle-w']").click()

# days=driver.find_elements(By.XPATH,"//td/a")
# for d in days:
#         if d.text==day:
#             d.click()


# by using select class
# ....................................................

driver.get("https://testautomationpractice.blogspot.com/")
driver.find_element(By.ID,'txtDate').click()
months=Select(driver.find_element(By.CLASS_NAME,"ui-datepicker-month"))
months.select_by_visible_text('Aug')
years=Select(driver.find_element(By.XPATH,"//select[@class='ui-datepicker-year' and not(@disabled)]"))
years.select_by_visible_text("2020")

days=driver.find_elements(By.XPATH,"//td/a")
for d in days:
    if d.text=='30':
        d.click()



















