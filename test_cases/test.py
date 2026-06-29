from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 启动Chrome浏览器
driver = webdriver.Chrome()
# 打开百度
driver.get("https://www.baidu.com")
time.sleep(2)

# 关闭浏览器
driver.quit()