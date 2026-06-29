from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
# 导入键盘按键工具
from selenium.webdriver.common.keys import Keys

def test_operate(driver):
    driver.get("https://cn.bing.com/")
    wait = WebDriverWait(driver,15)

    # 1、定位输入框，输入内容 send_keys() 【输入】
    input_box = wait.until(EC.element_to_be_clickable((By.ID, "sb_form_q")))
    input_box.send_keys("Selenium教程")

    # 2、清空输入框 clear() 【清空】
    input_box.clear()
    input_box.send_keys("pytest selenium常用操作")

    # 3、键盘回车代替点击按钮 Keys.ENTER 【键盘操作】
    input_box.send_keys(Keys.ENTER)

    # 4、获取页面标题 text / get_attribute() 【获取信息】
    page_title = driver.title
    print("当前网页标题：", page_title)


    # 断言判断结果
    assert "必应" in page_title or "搜索" in page_title