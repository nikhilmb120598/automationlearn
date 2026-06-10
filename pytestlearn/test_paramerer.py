import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


class Testparam:
    @pytest.mark.parametrize('user,pwd',[("admin","1234"),("nik","admin123"),("admin","admin123")])
    def test_par(self,user,pwd):
        options=webdriver.ChromeOptions()
        options.add_experimental_option('detach',True)
        self.driver=webdriver.Chrome(options=options)
        self.driver.maximize_window()
        self.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        time.sleep(3)
        self.driver.find_element(By.XPATH,"//input[@name='username']").send_keys(user)
        time.sleep(3)
        self.driver.find_element(By.XPATH,"//input[@name='password']").send_keys(pwd)
        time.sleep(3)
        self.driver.find_element(By.XPATH,"//button[@type='submit']").click()
        time.sleep(3)
        self.status=self.driver.find_element(By.XPATH,"//h6[@class='oxd-text oxd-text--h6 oxd-topbar-header-breadcrumb-module']")
        assert self.status
        time.sleep(4)
        self.driver.close()