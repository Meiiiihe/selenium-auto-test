# run.py
import sys
import os

# 🎯 核心黑科技：全自动获取当前运行脚本的根目录，并强行塞进 Python 的环境变量中
# 这样无论后面的代码在哪里 import 任何文件夹，都绝对不会报 ModuleNotFoundError
cur_path = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, cur_path)

# ------------ 下面才是你原本的 import 和 pytest 代码 ------------
import pytest

if __name__ == '__main__':
    print("🚀 自动化测试开始执行...")

    # 运行 test_cases
    pytest.main(["-vs", "./test_cases", "--alluredir=./reports/xml", "--clean-alluredir"])

    print("📊 正在生成 Allure 可视化测试报告...")
    os.system("chcp 65001 && allure generate ./reports/xml -o ./reports/html --clean")

    print("✅ 执行完毕！")