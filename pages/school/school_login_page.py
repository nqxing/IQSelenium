# -*- coding: utf-8 -*-
"""
智慧校园 - 登录页对象
所有智慧校园脚本共用登录逻辑:
- 打开智慧校园平台, 输入 userName/userPwd, 点 loginBtn
- 判断是否登录成功, 失败时截图到 Screenshots/登录失败截图_
"""
import os
import time

from selenium.webdriver.common.by import By

from common.base_page import BasePage
from config.config import SCREENSHOT_DIR


class SchoolLoginPage(BasePage):
    user_name_input = (By.ID, "userName")
    user_pwd_input = (By.ID, "userPwd")
    login_btn = (By.ID, "loginBtn")

    def __init__(self, driver, url):
        super().__init__(driver)
        self.url = url

    def login(self, username="admin", password="123456", fail_screenshot=True):
        """
        智慧校园登录
        :return True 登录成功 / False 登录失败
        """
        self.get(self.url)
        self.sleep(2)
        self.input_text(self.user_name_input, username)
        self.input_text(self.user_pwd_input, password)
        self.sleep(1)
        self.click(self.login_btn)
        self.sleep(2)

        u = self.find_element(self.user_name_input).get_attribute("value")
        if u:
            print("{0}，登录成功".format(u))
            return True

        print("登录失败，请检查账号密码或在Screenshots目录查看失败截图")
        if fail_screenshot:
            self.save_login_fail_screenshot()
        return False

    def save_login_fail_screenshot(self):
        if not os.path.exists(SCREENSHOT_DIR):
            os.makedirs(SCREENSHOT_DIR)
        date1 = time.strftime("%Y-%m-%d %H-%M-%S")
        fp = os.path.join(SCREENSHOT_DIR, "登录失败截图_{0}.png".format(date1))
        self.driver.save_screenshot(fp)
        print("失败截图保存: {0}".format(fp))

    # 打开指定应用页面
    def open_app(self, app_path):
        """打开智慧校园应用: url + /apps/xxx/index.html"""
        url = self.url.rstrip("/")
        self.driver.get(url + app_path if app_path.startswith("/") else url + "/" + app_path)
        self.sleep(2)