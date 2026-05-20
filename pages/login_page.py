# pages/login_page.py
from pages.base_page import BasePage

# 继承我们刚写好的 BasePage 基类
class LoginPage(BasePage):
    
    # 1. 元素定位器管理：把页面上的输入框、按钮的“特征码”集中定义在这里
    USERNAME_INPUT = "#user-name"       # 账号输入框
    PASSWORD_INPUT = "#password"        # 密码输入框
    LOGIN_BUTTON = "#login-button"      # 登录按钮
    ERROR_MESSAGE = "[data-test='error']"  # 登录失败时的红字报错框

    # 2. 页面业务行为封装
    def login_with(self, username: str, password: str):
        """在这个页面执行登录操作：输入账号、输入密码、点击登录"""
        self.input_text(self.USERNAME_INPUT, username)
        self.input_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_tip(self) -> str:
        """获取登录失败时的错误提示信息"""
        return self.get_text(self.ERROR_MESSAGE)