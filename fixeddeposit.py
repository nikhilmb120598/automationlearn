import time
import utility
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
options=webdriver.ChromeOptions()
options.add_experimental_option('detach',True)
options.add_argument("--desable-notifications")
driver=webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(10)
file=r"C:\Users\7345532\Desktop\nikki_excel.xlsx"
rows=utility.getrowcount(file,"Sheet4")
print("no of rows",rows)
columns=utility.getcolumncount(file,"Sheet4")
print("column count",columns)

for r in range(2,rows+1):
    price=utility.readdata(file,"Sheet4",r,1)
    interest=utility.readdata(file,"Sheet4",r,2)
    prd=utility.readdata(file,"Sheet4",r,3)
    


