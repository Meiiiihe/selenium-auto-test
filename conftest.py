# conftest.py
import pytest
from selenium import webdriver
from common.yaml_handler import config_data  # 👈 引入全局 YAML 配置


@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    _driver = webdriver.Chrome(options=options)

    # 🎯 不再死写 10 秒，而是从全局配置里动态读取超时时间！
    _driver.implicitly_wait(config_data.get('timeout', 10))

    yield _driver
    _driver.quit()