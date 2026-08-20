# -*- coding: utf-8 -*-
"""
天蛙-学生个人评价配置 测试
对应 Python: EvaluateConfig.py
"""
import pytest

from config.config import TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_evaluate_config")


@pytest.mark.tw
class TestEvaluateConfig:
    def test_student_eval_config(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        login.login_pc_loggin_btn(TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD)
        # 工作台
        bp.click(("xpath", "//*[@id='app']/div/div[1]/div/div[2]/ul/li[4]"))
        bp.sleep(2)
        # 打开操行评价
        tw_driver.get(TW_PC_URL + "/#/app/index?moduleId=8&moduleName=%E6%93%8D%E8%A1%8C%E8%AF%84%E4%BB%B7")
        bp.sleep(2)
        # 学生个人评价配置
        bp.click(("xpath", "//*[@id='app']/div/div[2]/div/ul/li[1]"))
        bp.sleep(2)
        # 配置评价活动
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[1]/div/div[2]/table/tbody/tr/td[2]/div/div/button[2]"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[1]/div[2]/div[2]/div[2]/div/ul/li[1]/div/div[2]/div[2]/div[1]"))
        bp.sleep(2)
        # 下一步 x4
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[1]/div[4]/button"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[2]/div[7]/button[2]"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[4]/div[4]/button[2]"))
        bp.sleep(2)
        # 完成
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[3]/div[6]/button[2]"))
        bp.sleep(2)
        log.info("天蛙-学生个人评价配置 测试通过！")
        bp.sleep(3)
        bp.quit()