# -*- coding: utf-8 -*-
"""
天蛙-积分中心基础设置 测试
对应 Python: PointsConfig.py
"""
import pytest

from config.config import TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_points_config")


@pytest.mark.tw
class TestPointsConfig:
    def test_points_config(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        # 打开天蛙综评, 登录
        def user_login():
            login.input_text(("xpath", "//*/input[@placeholder='账号/学籍号/手机号']"), TW_USER_TEACHER)
            login.input_text(("xpath", "//*/input[@placeholder='密码']"), TW_PASSWORD)
            login.click(("css selector", "p.loggin-btn"))
            bp.sleep(5)

        def point_page_open():
            tw_driver.get(TW_PC_URL + "#/teacher/appMg/integralBaseSet?moduleId=14&moduleName=%E7%A7%AF%E5%88%86%E4%B8%AD%E5%BF%83&active=%E5%9F%BA%E7%A1%80%E8%AE%BE%E7%BD%AE")
            bp.sleep(2)
            tw_driver.execute_script("arguments[0].click();", tw_driver.find_element(
                "xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[2]/div/form/div[1]/div/span"))
            bp.input_text(("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[2]/div/form/div[2]/div/div/input"), "积分配置(自动化测试)")
            bp.input_text(("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[2]/div/form/div[4]/div/div/div[2]/input"), "10")
            bp.input_text(("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[2]/div/form/div[5]/div/div/div[2]/input"), "10")
            bp.input_text(("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[2]/div/form/div[6]/div/div/div[2]/input"), "100")
            bp.click(("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[2]/div/form/div[9]/div/button/span"))

        def point_page_off():
            tw_driver.get(TW_PC_URL + "#/teacher/appMg/integralBaseSet?moduleId=14&moduleName=%E7%A7%AF%E5%88%86%E4%B8%AD%E5%BF%83&active=%E5%9F%BA%E7%A1%80%E8%AE%BE%E7%BD%AE")
            bp.sleep(2)
            tw_driver.execute_script("arguments[0].click();", tw_driver.find_element(
                "xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[2]/div/form/div[1]/div/span"))
            bp.click(("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[2]/div/form/div[8]/div/button/span"))

        tw_driver.get(TW_PC_URL + "#/login")
        user_login()
        # 验证积分中心状态
        try:
            msg = tw_driver.find_element("xpath", "//*[@id='app']/div/div[1]/div/div[2]/ul/li[4]").text
        except Exception:
            msg = ""
        if msg == "积分中心":
            print("原有状态为：积分设置已开启！")
            point_page_off()
            bp.sleep(2)
            user_login()
            bp.sleep(2)
            try:
                msg = tw_driver.find_element("xpath", "//*[@id='app']/div/div[1]/div/div[2]/ul/li[4]").text
            except Exception:
                msg = ""
            if msg == "积分中心":
                print("积分关闭失败！")
            else:
                print("积分关闭成功！")
        else:
            print("原有状态为：积分设置未开启！")
            point_page_open()
            bp.sleep(2)
            user_login()
            bp.sleep(2)
            try:
                msg = tw_driver.find_element("xpath", "//*[@id='app']/div/div[1]/div/div[2]/ul/li[4]").text
            except Exception:
                msg = ""
            if msg == "积分中心":
                print("积分设置成功！")
            else:
                print("积分设置失败！")
        bp.quit()