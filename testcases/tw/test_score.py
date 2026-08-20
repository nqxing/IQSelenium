# -*- coding: utf-8 -*-
"""
天蛙-成绩查询 测试
对应 Python: Score.py
"""
import os
import pytest

from config.config import TW_PC_URL, TW_APP_URL, TW_USER_TEACHER, TW_PASSWORD, PROJECT_ROOT
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_score")


@pytest.mark.tw
class TestScore:
    def test_score(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        login.login_pc_loggin_btn(TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD)
        # 工作台
        tw_driver.get(TW_PC_URL + "/#/teacher/desk")
        bp.sleep(2)
        # 成绩查询-创建考试
        tw_driver.get(TW_PC_URL + "/#/app/index?moduleId=6&moduleName=%E6%88%90%E7%BB%A9%E6%9F%A5%E8%AF%A2")
        bp.sleep(2)
        tw_driver.get(TW_PC_URL + "/#/app/tests/create?moduleId=6&moduleName=%E6%88%90%E7%BB%A9%E6%9F%A5%E8%AF%A2")
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div/form/div/div/div/div[2]/button"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div/div[3]/div/div/div/div[2]/form/div[2]/div/div/div[1]/div/span"))
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div/div[3]/div/div/div/div[2]/form/div[2]/div/div/div[2]/ul[2]/li[1]"))
        bp.sleep(2)
        # 考试科目-英语
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div/div[3]/div/div/div/div[2]/form/div[3]/div/div/div[1]/div/span"))
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div/div[3]/div/div/div/div[2]/form/div[3]/div/div/div[2]/ul[2]/li[2]"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div/div[3]/div/div/div/div[2]/form/div[3]/div/div/div[1]/div/i"))
        bp.sleep(2)
        # 考试年级-高三
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div/div[3]/div/div/div/div[2]/form/div[4]/div/div/div[1]/div/span"))
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div/div[3]/div/div/div/div[2]/form/div[4]/div/div/div[2]/ul[2]/li[3]"))
        bp.sleep(2)
        # 考试班级-高三(1)班
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div/div[3]/div/div/div/div[2]/form/div[5]/div/div/div[1]/div/span"))
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div/div[3]/div/div/div/div[2]/form/div[5]/div/div/div[2]/ul[2]/li[1]"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div/div[3]/div/div/div/div[2]/form/div[5]/div/div/div[1]/div/i"))
        bp.sleep(2)
        # 日期
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div/div[3]/div/div/div/div[2]/form/div[7]/div/div/div[1]/div"))
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div/div[3]/div/div/div/div[2]/form/div[7]/div/div/div[2]/div/div/div/div[2]/div/span[27]"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div/div[3]/div/div/div/div[2]/form/div[9]/button[1]/span"))
        bp.sleep(2)
        # 导入成绩
        tw_driver.get(TW_PC_URL + "/#/app/tests/import?moduleId=6&moduleName=%E6%88%90%E7%BB%A9%E6%9F%A5%E8%AF%A2")
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div/div[1]/div/div[2]/table/tbody/tr[1]/td[6]/div/div/button/span"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div[1]/div/div[2]/table/tbody/tr/td[3]/div/div/button/span"))
        bp.sleep(2)
        xls = os.path.join(PROJECT_ROOT, "..", "images", "2017-2018学年下学期高三期中考.xls")
        tw_driver.find_elements("css selector", "input[type='file']")[0].send_keys(os.path.abspath(xls))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[2]/div/div/div/div[2]/div/div/button[1]/span"))
        bp.sleep(2)
        # 查询
        tw_driver.get(TW_PC_URL + "/#/app/tests/search?moduleId=6&moduleName=%E6%88%90%E7%BB%A9%E6%9F%A5%E8%AF%A2")
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div[1]/div/div/div/div[2]/table/tbody/tr[1]/td[4]/div/div/button[1]/span"))
        bp.sleep(2)
        # APP 查看成绩
        tw_driver.set_window_size(400, 650)
        tw_driver.get(TW_APP_URL + "/mobile/login.html")
        bp.sleep(2)
        login.input_text(("css selector", "#account"), TW_USER_TEACHER)
        login.input_text(("css selector", "#pwd"), TW_PASSWORD)
        bp.sleep(1)
        bp.click(("css selector", "#login"))
        bp.sleep(2)
        tw_driver.get(TW_APP_URL + "/mobile/achievement/index.html")
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='leftData']/div[1]/a/span"))
        bp.sleep(5)
        bp.quit()