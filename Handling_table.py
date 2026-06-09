# from selenium import webdriver
# from selenium.webdriver.common.by import By
# options=webdriver.ChromeOptions()
# options.add_experimental_option('detach',True)
# driver=webdriver.Chrome(options=options)
# driver.maximize_window()
# driver.implicitly_wait(10)
# driver.get('https://testautomationpractice.blogspot.com/')

# # counting Rows and Colums 
# # .......................................................

# no_of_rows=len(driver.find_elements(By.XPATH,'//table[@name="BookTable"]//tr'))
# no_of_coloumns=len(driver.find_elements(By.XPATH,"//table[@name='BookTable']//tr[2]//td"))
# # print(no_of_rows)
# # print(no_of_coloumns)


# # iterating all data in table
# # ...............................................................

# # for r in range(2,no_of_rows+1):
# #     for c in range(1,no_of_coloumns+1):
# #         data=driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(r)+"]//td["+str(c)+"]").text
# #         print(data,end="   ")

# #     print()
        
# # reading data based on conditions
# # ..............................................................
# for r in range(2,no_of_rows+1):
#     data1=driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(r)+"]//td[2]").text
#     if data1=='Animesh':
#         bookname=driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(r)+"]//td[1]").text
#         subject=driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(r)+"]//td[3]").text
#         price=driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(r)+"]//td[4]").text
#         print(bookname," ",subject," ",price,data1)



# ............................................................................................................
from selenium import webdriver
from selenium.webdriver.common.by import By
options=webdriver.ChromeOptions()
options.add_experimental_option('detach',True)
driver=webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(10)
driver.get('https://testautomationpractice.blogspot.com/')
rows=len(driver.find_elements(By.XPATH,"//table[@name='BookTable']//tr"))
columns=len(driver.find_elements(By.XPATH,"//table[@name='BookTable']//tr[2]//td"))
print(rows)
print(columns)


# printing all data in table
for r in range(2,rows+1):
    for c in range(1,columns+1):
        data=driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(r)+"]//td["+str(c)+"]").text
        # data=driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(r)+"]//td["+str(c)+"]").text
        print(data,end=" ")
    print()

# Iterating values based on condition
for r in range(2,rows+1):
    data1=data=driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(r)+"]//td[1]").text
    if data1=='Master In Selenium':
        auther=driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(r)+"]//td[2]").text
        subject=driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(r)+"]//td[3]").text
        price=driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(r)+"]//td[4]").text
        print(data1,"  ",subject,"  ",auther,"  ",price, end=" ")
driver.close()