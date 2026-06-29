from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

# 1. 打开必应首页 + 窗口操作（最大化、自定义尺寸）
def test_bing_window_opt(driver):
    driver.get("https://cn.bing.com/")
    # 窗口最大化
    driver.maximize_window()
    # 自定义宽高
    driver.set_window_size(1000, 700)
    # 断言页面正常打开
    assert "必应" in driver.title

# 2. 搜索框输入文字
def test_bing_input_content(driver):
    driver.get("https://cn.bing.com/")
    wait = WebDriverWait(driver, 15)
    input_ele = wait.until(EC.element_to_be_clickable((By.ID, "sb_form_q")))
    input_ele.send_keys("Selenium + Pytest 自动化")
    assert 1 == 1

# 3. 清空输入框
def test_bing_clear_input(driver):
    driver.get("https://cn.bing.com/")
    wait = WebDriverWait(driver, 15)
    input_ele = wait.until(EC.element_to_be_clickable((By.ID, "sb_form_q")))
    input_ele.send_keys("测试文字")
    input_ele.clear()  # 清空
    assert 1 == 1

# 4. 键盘回车提交搜索
def test_bing_enter_search(driver):
    driver.get("https://cn.bing.com/")
    wait = WebDriverWait(driver, 15)
    input_ele = wait.until(EC.element_to_be_clickable((By.ID, "sb_form_q")))
    input_ele.send_keys("Python自动化测试")
    input_ele.send_keys(Keys.ENTER)  # 回车提交
    # 断言跳转成功
    assert "搜索" in driver.title

# 5. 获取元素属性、页面标题、当前URL
def test_bing_get_attr(driver):
    driver.get("https://cn.bing.com/")
    wait = WebDriverWait(driver, 15)
    input_ele = wait.until(EC.element_to_be_clickable((By.ID, "sb_form_q")))
    # 获取元素id属性值
    ele_id = input_ele.get_attribute("id")
    # 获取页面标题
    title = driver.title
    # 获取当前网址
    url = driver.current_url
    print(f"元素ID：{ele_id}")
    print(f"页面标题：{title}")
    print(f"当前地址：{url}")
    assert ele_id == "sb_form_q"

# 6. 浏览器前进、后退、刷新
def test_bing_navigate_opt(driver):
    driver.get("https://cn.bing.com/")
    # 跳转到百度
    driver.get("https://www.baidu.com/")
    driver.back()   # 后退回到必应
    driver.forward()# 前进回到百度
    driver.refresh()# 刷新当前页面
    assert "baidu" in driver.current_url