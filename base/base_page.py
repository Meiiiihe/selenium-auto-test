# base/base_page.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from common.log_handler import logger  # 👈 引入全局日志对象

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 10

    def find_element(self, locator):
        # 👈 自动记录寻找元素的日志
        logger.info(f"🔍 正在定位元素，定位方式和表达式: {locator}")
        return WebDriverWait(self.driver, self.timeout).until(
            EC.presence_of_element_located(locator)
        )

    def type(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
        # 👈 自动记录输入动作的日志
        logger.info(f"⌨️ 在元素 {locator} 中输入文本: {text}")

    def click(self, locator):
        self.find_element(locator).click()
        # 👈 自动记录点击动作的日志
        logger.info(f"🖱️ 点击了元素: {locator}")