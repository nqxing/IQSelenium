# -*- coding: utf-8 -*-
"""
天蛙综评 - 登录页对象
对应 Python: UserLogin.py (UserLogin_PC / UserLogin_App)
"""
from selenium.webdriver.common.by import By

from common.base_page import BasePage


class UserLoginPage(BasePage):
    """天蛙综评 PC/App 登录"""
    # PC 端
    account_input = (By.XPATH, "//*/input[@placeholder='账号/学籍号/手机号']")
    password_input = (By.XPATH, "//*/input[@placeholder='密码']")
    login_btn = (By.XPATH, "//*/p[text()='登录']")
    login_btn2 = (By.CSS_SELECTOR, "p.loggin-btn")

    # App 端
    app_account_input = (By.XPATH, "//*/input[@placeholder='用户名']")
    app_password_input = (By.XPATH, "//*/input[@placeholder='密码']")
    app_login_btn = (By.XPATH, "//*/a[text()='登录']")
    # 旧 App 端 (mobile/stuCourse 系列)
    mobile_account_input = (By.CSS_SELECTOR, "#account")
    mobile_password_input = (By.CSS_SELECTOR, "#pwd")
    mobile_login_btn = (By.CSS_SELECTOR, "#login")

    def login_pc(self, url, username, password):
        """PC 端登录 (对应 UserLogin.UserLogin_PC)"""
        self.get(url + "#/login")
        self.sleep(2)
        self.input_text(self.account_input, username)
        self.input_text(self.password_input, password)
        self.click(self.login_btn)
        self.sleep(5)

    def login_pc_loggin_btn(self, url, username, password):
        """PC 端登录 (使用 p.loggin-btn 按钮的脚本通用)"""
        self.get(url + "/#/login")
        self.input_text(self.account_input, username)
        self.input_text(self.password_input, password)
        self.sleep(1)
        self.click(self.login_btn2)
        self.sleep(3)

    def login_pc_by_url(self, url, username, password, login_selector=None):
        """通用 PC 登录: 支持指定登录按钮 css"""
        self.get(url.rstrip("/") + "/#/login")
        self.input_text(self.account_input, username)
        self.input_text(self.password_input, password)
        self.sleep(1)
        if login_selector:
            self.click((By.CSS_SELECTOR, login_selector))
        else:
            self.click(self.login_btn)
        self.sleep(5)

    def login_app(self, url, username, password):
        """App(微信)端登录 - 新版 (对应 UserLogin.UserLogin_App)"""
        self.get(url + "#/login")
        self.sleep(3)
        self.input_text(self.app_account_input, username)
        self.input_text(self.app_password_input, password)
        self.click(self.app_login_btn)
        self.sleep(5)

    def login_mobile(self, url, username, password):
        """App(微信)端登录 - 旧版 mobile 页面 (#account/#pwd)"""
        self.get(url)
        self.sleep(2)
        self.input_text(self.mobile_account_input, username)
        self.input_text(self.mobile_password_input, password)
        self.sleep(1)
        self.click(self.mobile_login_btn)
        self.sleep(2)