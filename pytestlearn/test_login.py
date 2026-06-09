import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import pytest
class Testlogs:
    @pytest.mark.run(4)
    def test_open(self,setup):
        print("Driver object: ", setup)
        driver: webdriver.Chrome = setup
        # driver.get("https://testautomationpractice.blogspot.com/")
        # driver.find_element(By.XPATH,"")
        print(driver.title)

    @pytest.mark.run(1)    
    @pytest.mark.skip
    def test_fillfields(self,setup):
        driver:webdriver.Chrome=setup
        # driver.get("https://testautomationpractice.blogspot.com/")
        driver.find_element(By.ID,"name").send_keys("nikhil MB")
        time.sleep(3)
        driver.find_element(By.ID,"email").send_keys("nikhilmb120698@gmail.com")
        time.sleep(3)
        driver.find_element(By.CSS_SELECTOR,"[placeholder='Enter Phone']").send_keys("7813034902")
        time.sleep(3)
        driver.find_element(By.ID,"textarea").send_keys("Nikhilmb  s/o basavarajappa mh")
        time.sleep(3)
        print("nikhil")


    @pytest.mark.dependency(depends=["test_fillfields"])
    @pytest.mark.order(3)
    def test_radio(self,setup):
        driver:webdriver.Chrome=setup
        driver.find_element(By.XPATH,"//input[@id='male']").click()
        assert True
    
    @pytest.mark.order(2)
    def test_checkbox(self,setup):
        driver:webdriver.Chrome=setup
        opt=Select(driver.find_element(By.XPATH,"//select[@id='country']"))
        for o in opt.options:
            o.click()
            time.sleep(2)
    @pytest.mark.order(6)
    def test_options(self,setup):
        driver:webdriver.Chrome=setup
        check=driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@value,'day')]")
        for c in check:
            c.click()

    @pytest.mark.order(7)
    def test_date(self,setup):
        driver:webdriver.Chrome=setup
        # driver.find_element(By.ID,"datepicker").send_keys("05/12/20020")
        time.sleep(3)
        driver.find_element(By.NAME,"SelectedDate").click()
        time.sleep(3)
        month=Select(driver.find_element(By.XPATH,"//select[@aria-label='Select month']"))
        month.select_by_visible_text('Aug')
        time.sleep(3)
        year=Select(driver.find_element(By.XPATH,"//select[@aria-label='Select year']"))
        year.select_by_visible_text("2020")
        time.sleep(3)
        
        days=driver.find_elements(By.XPATH,"//td/a")
         
        for d in days:
            if d.text=='20':
                d.click()
        time.sleep(3)

    @pytest.mark.order(5)
    def test_date2(self,setup):
        driver:webdriver.Chrome=setup
        driver.find_element(By.ID,"datepicker").click()
        mnth='November'
        yrs='2020'
        day='15'

        while True:
            month=driver.find_element(By.XPATH,"//span[@class='ui-datepicker-month']")
            year=driver.find_element(By.XPATH,"//span[@class='ui-datepicker-year']")
            if month.text==mnth and year.text==yrs:
                break
            else:
                driver.find_element(By.XPATH,"//span[@class='ui-icon ui-icon-circle-triangle-w']").click()

        dys=driver.find_element(By.XPATH,"//td/a")
        if dys.text==day:
            dys.click()


    def test_file(self,setup):
        driver:webdriver.Chrome=setup
        driver.find_element(By.ID,"singleFileInput").send_keys(r"C:\Users\7345532\Downloads\Python Programming.pdf")
        time.sleep(3)

    def test_table(self,setup):
        driver:webdriver.Chrome=setup
        rows=len(driver.find_elements(By.XPATH,"//table[@name='BookTable']//tr"))
        columns=len(driver.find_elements(By.XPATH,"//table[@name='BookTable']//tr[2]//td"))
        print(rows)
        print(columns)

        for r in range(2,rows+1):
            for c in range(1,columns+1):
                data=driver.find_element(By.XPATH,"//table[@name='BookTable']//tr["+str(r)+"]//td["+str(c)+"]")
                print(data,end=" ")
        


    

        



   

