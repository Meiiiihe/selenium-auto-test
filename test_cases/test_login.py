# test_cases/test_login.py
import pytest
import os  # 👈 引入 os 库
from page_objects.login_page import LoginPage
from common.excel_handler import read_excel
from common.yaml_handler import config_data

class TestLogin:
    # 🎯 核心黑科技：动态获取当前项目的根目录
    # os.path.abspath(__file__) 获取当前 test_login.py 的绝对路径
    # 连续两层 dirname 就能一路上溯到项目的根目录：F:\ui-auto-test\selenium
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # 拼装出完美的绝对路径：F:\ui-auto-test\selenium\data\login_cases.xlsx
    EXCEL_PATH = os.path.join(BASE_DIR, "data", "login-case.xlsx")

    # 1. 把拼接好的绝对路径传给工具函数
    cases_data = read_excel(EXCEL_PATH)

    # 2. 动用 pytest 的核心大招：参数化数据驱动
    @pytest.mark.parametrize("case", cases_data)
    def test_login_success(self, driver, case):
        print(f"▶️ 正在执行用例：{case['case_id']} - {case['title']}")

        # 🎯 以前是硬编码网址，现在直接从 YAML 动态读取！
        driver.get(config_data['base_url'])

        login_page = LoginPage(driver)
        login_page.login_to_system(case['username'], case['password'])

        actual_title = driver.title
        expected_kw = case['title_keyword']
        assert expected_kw in actual_title, f"❌ 断言失败！实际标题为: {actual_title}"