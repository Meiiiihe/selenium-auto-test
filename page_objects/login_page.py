# page_objects/login_page.py
from selenium.webdriver.common.by import By
from base.base_page import BasePage

class LoginPage(BasePage):
    # 这里的定位器对应下面我们要访问的真实测试网站
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "submit")  # 👈 检查这里是不是 "submit"

    def login_to_system(self, username, password):
        self.type(self.USERNAME_INPUT, username)
        self.type(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)