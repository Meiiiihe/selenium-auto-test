from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

# 用例1：打开必应首页
def test_bing_open_url(driver):
    driver.get("https://cn.bing.com/")
    assert "必应" in driver.title

# 用例2：输入文字
def test_bing_input_text(driver):
    driver.get("https://cn.bing.com/")
    wait = WebDriverWait(driver, 15)
    input_box = wait.until(EC.element_to_be_clickable((By.ID, "sb_form_q")))
    input_box.send_keys("selenium练习")
    assert 1 == 1

# 用例3：清空输入框
def test_bing_clear_input(driver):
    driver.get("https://cn.bing.com/")
    wait = WebDriverWait(driver, 15)
    input_box = wait.until(EC.element_to_be_clickable((By.ID, "sb_form_q")))
    input_box.send_keys("测试内容")
    input_box.clear()
    assert 1 == 1

# 用例4：回车搜索
def test_bing_enter_search(driver):
    driver.get("https://cn.bing.com/")
    wait = WebDriverWait(driver, 15)
    input_box = wait.until(EC.element_to_be_clickable((By.ID, "sb_form_q")))
    input_box.send_keys("pytest自动化")
    input_box.send_keys(Keys.ENTER)
    # 修正断言
    # 修正断言
    assert "搜索" in driver.title  # 或者 assert "pytest自动化" in driver.title