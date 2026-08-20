# -*- coding: utf-8 -*-
"""
天蛙综评-奖惩管理 测试
对应 Python: HonorPenalty.py
"""
import os
import pytest

from config.config import (TW_PC_URL, TW_APP_URL, TW_USER_TEACHER, TW_PASSWORD, PROJECT_ROOT)
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_honor_penalty")


@pytest.mark.tw
class TestHonorPenalty:
    def test_honor_penalty(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        # 老师 PC 登录
        login.login_pc_loggin_btn(TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD)
        # 评价管理
        bp.click(("xpath", "//*[@id='submenu_3']/div"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='submenu_3']/ul/li[3]"))
        bp.sleep(1)
        # 登记荣誉
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[1]/div/div[1]/div[2]/button"))
        bp.sleep(1)
        bp.input_text(("xpath", "//*[@id='layout-content-main']/div/form/div[1]/div/div/input"), "锐达杯软件大赛")
        bp.input_text(("xpath", "//*[@id='layout-content-main']/div/form/div[2]/div/div/textarea"), "锐达杯软件大赛-荣誉介绍")
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[3]/div/div/div[1]"))
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[3]/div/div/div[2]/ul[2]/li[1]"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[4]/div/div/div[1]"))
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[4]/div/div/div[2]/ul[2]/li[1]"))
        bp.sleep(1)
        bp.input_text(("xpath", "//*[@id='layout-content-main']/div/form/div[5]/div/div/input"), "锐达互动科技有限公司")
        bp.sleep(1)
        # 荣誉时间
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[6]/div/div/div[1]/div"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[6]/div/div/div[2]/div/div/div/div[2]/div/span[5]"))
        bp.sleep(1)
        bp.input_text(("xpath", "//*[@id='layout-content-main']/div/form/div[7]/div/div/input"), "一等奖")
        # 荣誉成员
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[9]/div/div/div/div/img"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[9]/div/div/div[2]/div/div/div/div[2]/div/div[1]/div/div[1]/div[2]/div[1]/div/div[1]/div/span"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[9]/div/div/div[2]/div/div/div/div[2]/div/div[1]/div/div[1]/div[2]/div[1]/div/div[2]/ul[2]/li[1]"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[9]/div/div/div[2]/div/div/div/div[2]/div/div[1]/div/div[1]/div[3]/div/div/div[2]/div/ul[1]/li[1]/label/span/input"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[9]/div/div/div[2]/div/div/div/div[2]/div/div[2]/button[1]"))
        bp.sleep(1)
        # 上传获奖证书
        img = os.path.join(PROJECT_ROOT, "..", "images", "ly.png")
        tw_driver.find_elements("css selector", "input[type='file']")[0].send_keys(os.path.abspath(img))
        bp.sleep(2)
        # 保存
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[10]/div/button"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[1]/div/div[2]/ul[2]/li[4]/button[1]"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[1]/span[2]/span[1]"))
        bp.sleep(2)
        # 惩罚管理
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div/div[1]/div/div/div/div[3]"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[2]/div/div[1]/div[2]/button"))
        bp.sleep(1)
        bp.input_text(("xpath", "//*[@id='layout-content-main']/div/form/div[1]/div/div/input"), "惩罚名称")
        bp.input_text(("xpath", "//*[@id='layout-content-main']/div/form/div[2]/div/div/textarea"), "惩罚介绍 惩罚介绍 惩罚介绍 惩罚介绍")
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[3]/div/div/div[1]"))
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[3]/div/div/div[2]/ul[2]/li[1]"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[4]/div/div/div[1]"))
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[4]/div/div/div[2]/ul[2]/li[1]"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[5]/div/div/div[1]/div/input"))
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[5]/div/div/div[2]/div/div/div/div[2]/div/span[5]"))
        bp.sleep(1)
        # 惩罚成员
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[6]/div/div/div/div/img"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[6]/div/div/div[2]/div/div/div/div[2]/div/div[1]/div/div[1]/div[2]/div[1]/div/div[1]/div/span"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[6]/div/div/div[2]/div/div/div/div[2]/div/div[1]/div/div[1]/div[2]/div[1]/div/div[2]/ul[2]/li[1]"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[6]/div/div/div[2]/div/div/div/div[2]/div/div[1]/div/div[1]/div[3]/div/div/div[2]/div/ul[1]/li[1]/label/span/input"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[6]/div/div/div[2]/div/div/div/div[2]/div/div[2]/button[1]"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/form/div[7]/div/button"))
        bp.sleep(1)

        # ===== APP 奖惩管理查看 =====
        tw_driver.set_window_size(400, 650)
        tw_driver.get(TW_APP_URL + "/#/login")
        bp.sleep(2)
        login.input_text(("css selector", "#account"), TW_USER_TEACHER)
        login.input_text(("css selector", "#pwd"), TW_PASSWORD)
        bp.sleep(1)
        bp.click(("css selector", "#login"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='teacher_home']/div[8]"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='evaList']/div[1]/div"))
        bp.sleep(2)
        bp.click(("xpath", "/html/body/header/a"))
        bp.sleep(1)
        log.info("天蛙综评，奖惩管理 测试通过！")
        bp.sleep(5)
        bp.quit()