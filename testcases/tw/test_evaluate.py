# -*- coding: utf-8 -*-
"""
天蛙综评-操行评价-我的评价-评价学生 测试
对应 Python: Evaluate.py
"""
import os
import pytest

from config.config import (TW_PC_URL, TW_APP_URL, TW_USER_TEACHER, TW_PASSWORD, PROJECT_ROOT)
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_evaluate")


@pytest.mark.tw
class TestEvaluate:
    def test_evaluate_student(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        # 老师 PC 登录
        login.login_pc_loggin_btn(TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD)
        # 打开操行评价
        tw_driver.get(TW_PC_URL + "/#/app/index?moduleId=8&moduleName=操行评价")
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='app']/div/div[1]/div/div/ul/li[2]"))
        bp.sleep(2)
        mode_type = tw_driver.find_element("xpath", "//*[@id='layout-main']/div/div[2]/div[2]/div/ul[2]/li[2]").text.strip()
        print("评价方式=%s" % mode_type)

        if mode_type == "星级评价":
            bp.click(("xpath", "//*[@id='layout-main']/div/div[2]/div[2]/div/ul[2]/li[5]/div/div/button"))
            bp.sleep(2)
            bp.click(("xpath", "//*[@id='layout-main']/div/div[4]/div[2]/div[1]/div[1]/div/div[1]/button"))
            bp.sleep(2)
            bp.click(("xpath", "//*[@id='layout-main']/div/div[5]/div/div/div/div/div[2]/div/div[1]/div/div[1]/div[2]/div[1]/div/div[1]/div/span"))
            bp.sleep(2)
            bp.click(("xpath", "//*[@id='layout-main']/div/div[5]/div/div/div/div/div[2]/div/div[1]/div/div[1]/div[2]/div[1]/div/div[2]/ul[2]/li"))
            bp.sleep(2)
            bp.click(("xpath", "//*[@id='layout-main']/div/div[5]/div/div/div/div/div[2]/div/div[1]/div/div[1]/div[3]/div/div/div[2]/div/ul[1]/li[1]/label/span/input"))
            bp.sleep(2)
            bp.click(("xpath", "//*[@id='layout-main']/div/div[5]/div/div/div/div/div[2]/div/div[2]/button[1]"))
            bp.sleep(2)
            bp.input_text(("xpath", "//*[@id='layout-main']/div/div[4]/div[2]/div[2]/div[3]/ul[1]/li[2]/textarea"), "一般")
            bp.sleep(2)
            img = os.path.join(PROJECT_ROOT, "..", "images", "ly.png")
            tw_driver.find_element("xpath", "//*[@id='layout-main']/div/div[4]/div[2]/div[2]/div[3]/ul[2]/li[2]/div/div/div/input").send_keys(os.path.abspath(img))
            bp.sleep(2)
        elif mode_type == "分数评价":
            bp.click(("xpath", "//*[@id='layout-main']/div/div[2]/div[2]/div/ul[2]/li[5]/div/div/button"))
            bp.sleep(2)
            bp.input_text(("xpath", "//*[@id='layout-main']/div/div[4]/div[2]/div[7]/div[3]/ul[1]/li[2]/textarea"), "一般")
            bp.sleep(2)
            img = os.path.join(PROJECT_ROOT, "..", "images", "ly.png")
            tw_driver.find_element("xpath", "//*[@id='layout-main']/div/div[4]/div[2]/div[2]/div[3]/ul[2]/li[2]/div/div/div/input").send_keys(os.path.abspath(img))
            bp.sleep(2)
        elif mode_type == "自定义评价":
            bp.click(("xpath", "//*[@id='layout-main']/div/div[2]/div[2]/div/ul[6]/li[5]/div/div/button"))
            bp.sleep(2)
            bp.input_text(("xpath", "//*[@id='layout-main']/div/div[4]/div[2]/div[7]/div[3]/ul[1]/li[2]/textarea"), "一般")
            bp.sleep(2)
            img = os.path.join(PROJECT_ROOT, "..", "images", "ly.png")
            tw_driver.find_element("xpath", "//*[@id='layout-main']/div/div[4]/div[2]/div[2]/div[3]/ul[2]/li[2]/div/div/div/input").send_keys(os.path.abspath(img))
            bp.sleep(2)
        # 提交评价
        bp.click(("css selector", "button.ivu-btn.ivu-btn-primary"))
        bp.sleep(2)
        # APP 查看评价记录
        tw_driver.set_window_size(400, 650)
        tw_driver.get(TW_APP_URL + "/#/evaluate/recordList")
        bp.sleep(2)
        login.input_text(("css selector", "#account"), TW_USER_TEACHER)
        login.input_text(("css selector", "#pwd"), TW_PASSWORD)
        bp.sleep(1)
        bp.click(("css selector", "#login"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='teacher_home']/div[5]/a/img"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='behaviour']/div[1]/div[2]/span[1]"))
        bp.sleep(3)
        bp.quit()