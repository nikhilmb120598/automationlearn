from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
@pytest.fixture()
def setup():
    options=webdriver.ChromeOptions()
    # options.add_experimental_option("detach",True)
    driver=webdriver.Chrome(options=options)
    driver.maximize_window()
    driver.get("https://testautomationpractice.blogspot.com/")
    yield driver
    # driver.close()