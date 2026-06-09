from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains,Keys
from selenium.webdriver.support.select import Select
options=webdriver.ChromeOptions()
options.add_experimental_option('detach',True)
driver=webdriver.Chrome(options=options)
driver.maximize_window()
driver.get('https://testautomationpractice.blogspot.com/')
driver.save_screenshot("testautomation.png")
driver.switch_to.new_window('tab')
driver.get("https://www.amazon.in/dp/B09491F17Q/ref=sspa_dk_detail_0?psc=1&pd_rd_i=B09491F17Q&pd_rd_w=AvjwN&content-id=amzn1.sym.1ab86ed4-e009-4190-bbae-77cbcace0264&pf_rd_p=1ab86ed4-e009-4190-bbae-77cbcace0264&pf_rd_r=9ZRKWB8XMWV20AAMTSTQ&pd_rd_wg=WFCPK&pd_rd_r=d6ad4bcc-aec8-42c4-8837-31ab2be95eff&sp_csd=d2lkZ2V0TmFtZT1zcF9kZXRhaWxfdGhlbWF0aWM&spLa=ZW5jcnlwdGVkUXVhbGlmaWVyPUEzNTFROVIxOVdJNDlTJmVuY3J5cHRlZElkPUEwMTM1NTY3MjNWM1o4MFRHVEcxQSZlbmNyeXB0ZWRBZElkPUExMDIyMDU1WUZVTjIxU1ZZN1JWJndpZGdldE5hbWU9c3BfZGV0YWlsX3RoZW1hdGljJmFjdGlvbj1jbGlja1JlZGlyZWN0JmRvTm90TG9nQ2xpY2s9dHJ1ZQ==")
driver.save_screenshot(r"C:\Users\7345532\Desktop\selenium_python\automation\homepage.png")