# -*- coding: utf-8 -*-
"""
天蛙-老师评价学生 (App端) 测试
对应 Python: EvaluateApp.py
"""
import pytest

from config.config import TW_APP_URL, TW_USER_TEACHER, TW_PASSWORD
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_evaluate_app")


@pytest.mark.tw
class TestEvaluateApp:
    def test_evaluate_app(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        tw_driver.set_window_size(400, 850)
        tw_driver.get(TW_APP_URL + "/#/login.html")
        bp.sleep(2)
        login.input_text(("css selector", "#account"), TW_USER_TEACHER)
        login.input_text(("css selector", "#pwd"), TW_PASSWORD)
        bp.sleep(1)
        bp.click(("css selector", "#login"))
        bp.sleep(3)
        # 评价任务
        bp.click(("xpath", "//*[@id='mission']/a/img"))
        bp.sleep(3)
        bp.click(("xpath", "//*[@id='behaviour']/div[1]/div[2]/span[1]"))
        bp.sleep(3)
        bp.click(("xpath", "//*[@id='saveBtn']"))
        bp.sleep(3)
        print("操作成功")
        bp.click(("xpath", "//*[@id='back']"))
        bp.sleep(3)
        try:
            bp.click(("xpath", "/html/body/div[4]/div[2]/div[2]/a[2]"))
        except Exception:
            pass
        bp.sleep(5)
        bp.click(("xpath", "/html/body/header/a"))
        bp.sleep(3)
        # 评价记录
        bp.click(("xpath", "//*[@id='record']/a/img"))
        bp.sleep(5)
        bp.click(("xpath", "//*[@id='evaList']/div[1]/div/div[1]/div"))
        bp.sleep(5)
        bp.quit()