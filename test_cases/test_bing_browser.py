def test_browser_opt(driver):
    driver.get("https://cn.bing.com/")
    # 窗口最大化
    driver.maximize_window()
    # 自定义窗口大小 宽，高
    driver.set_window_size(800,600)
    driver.get("https://www.baidu.com")
    # 后退上一页
    driver.back()
    # 前进下一页
    #driver.forward()
    # 刷新页面
    driver.refresh()
    # 获取当前网址
    print(driver.current_url)
    assert "bing" in driver.current_url