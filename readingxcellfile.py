# Reading date in excel
# ..........................................................................

# import openpyxl
# file=r"C:\Users\7345532\Desktop\nikki_excel.xlsx"
# workbook=openpyxl.load_workbook(file)
# sheet=workbook["Sheet1"]
# print(sheet.max_column)
# print(sheet.max_row)
# rows=sheet.max_row
# clms=sheet.max_column

# # for r in range(1,rows+1):
# #     for c in range(1,clms+1):
# #         print(sheet.cell(r,c).value,end="   ")
# #     print()

# for c in range(1,clms+1):
#     values=sheet.cell(6,c).value
#     print(values,end=" ")

# ................................................................................

# writing data into excel
# .......................................
# import openpyxl
# file=r"C:\Users\7345532\Desktop\nikki_excel.xlsx"
# workbook=openpyxl.load_workbook(file)
# sheet=workbook["Sheet2"]
# sheet.cell(1,1).value="hii nikhil"
# #
# workbook.save(file)
# print(sheet.cell(1,1).value)
# .................................................................................................................



# data driven testing for login page
# import time

# import openpyxl
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# options=webdriver.ChromeOptions()
# driver=webdriver.Chrome(options=options)
# options.add_experimental_option('detach',True)
# driver.implicitly_wait(10)

# file=r"C:\Users\7345532\Desktop\nikki_excel.xlsx"
# workbook=openpyxl.load_workbook(file)
# sheet=workbook['Sheet2']
# rows=sheet.max_row
# colms=sheet.max_column

# print(rows)
# print(colms)

# for r in range(2,rows+1):
#     username=sheet.cell(r,1).value
#     password=sheet.cell(r,2).value
#     # print(username)
#     # print(password)
#     driver.maximize_window()
#     driver.get('http://sdapps-sd-tp7:8000/login/')
#     driver.find_element(By.ID,"email").send_keys(username)
#     time.sleep(3)
#     driver.find_element(By.ID,"password").send_keys(password)
#     time.sleep(3)
#     driver.find_element(By.XPATH,"//button[text()='Login']").click()
#     time.sleep(3)
   
#     if driver.title=='Tool Selector':
#         print('login succesfully')
#         sheet.cell(r,3).value="pass"
#         workbook.save(file)
#     else:
#          print("incorect mail and password")
#          sheet.cell(r,3).value="fail"
#          workbook.save(file)
# ..............................................................................................................
import time
import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
file=r"C:\Users\7345532\Desktop\nikki_excel.xlsx"
workbook=openpyxl.load_workbook(file)
sheet=workbook["Sheet3"]
rows=sheet.max_row
colums=sheet.max_column

for r in range(2,rows+1):
    username=sheet.cell(r,1).value
    password=sheet.cell(r,2).value
    driver.get("http://sdapps-sd-tp7:8000/login/")
    driver.maximize_window()
    driver.find_element(By.ID,"email").send_keys(username)
    time.sleep(3)
    driver.find_element(By.ID,"password").send_keys(password)
    time.sleep(3)
    driver.find_element(By.XPATH,"//button[text()='Login']").click()
    time.sleep(3)

    if driver.title=="Tool Selector":
        print("login succesfully")
        sheet.cell(r,3).value="pass"
        workbook.save(file)
    else:
        print("incorrect  password")
        sheet.cell(r,3).value="fail"
        workbook.save(file)














