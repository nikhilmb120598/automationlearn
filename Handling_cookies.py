from selenium import webdriver
from selenium.webdriver.common.by import By
options=webdriver.ChromeOptions()
options.add_experimental_option('detach',True)
driver=webdriver.Chrome(options=options)
driver.maximize_window()
driver.implicitly_wait(10)
driver.get("https://www.amazon.in/?&tag=googhydrabk1-21&ref=pd_sl_5szpgfto9i_e&adgrpid=155259813593&hvpone=&hvptwo=&hvadid=674893540034&hvpos=&hvnetw=g&hvrand=13094866452747230834&hvqmt=e&hvdev=c&hvdvcmdl=&hvlocint=&hvlocphy=9061998&hvtargid=kwd-64107830&hydadcr=14452_2316413&gad_source=1")
# coookie=driver.get_cookies()
# print(len(coookie))
# for c in coookie:
#     print(c)
#     print(c.get("name"),",",c.get("value")),

driver.add_cookie({"name":"my_cookies","value":"12345"})
coookie=driver.get_cookies()
print(len(coookie))
for c in coookie:
    print(c)
    print(c.get("name"),",",c.get("value")),