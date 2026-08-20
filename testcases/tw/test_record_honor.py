# -*- coding: utf-8 -*-
"""
天蛙综评-写实记录-荣誉成就 测试
对应 Python: RecordHonor.py
"""
import os
import pytest
from selenium.webdriver.common.action_chains import ActionChains

from config.config import TW_PC_URL, TW_USER_STUDENT2, TW_PASSWORD, PROJECT_ROOT
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_record_honor")


@pytest.mark.tw
class TestRecordHonor:
    def test_honor(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        login.login_pc(TW_PC_URL, TW_USER_STUDENT2, TW_PASSWORD)
        bp.click(("css selector", "div.rt_btn > button"))
        bp.sleep(2)
        bp.click(("css selector", "div.recordTypeItem > img[src='/static/img/honorRecord.207e755.png']"))
        bp.sleep(2)
        bp.input_text(("css selector", "textarea[placeholder='请输入荣誉介绍']"), "wenming的个人荣誉成就介绍+自动化测试使用2018")
        bp.sleep(2)
        # 上传图片
        cmo = os.path.join(PROJECT_ROOT, "..", "images", "CMO.jpg")
        ly = os.path.join(PROJECT_ROOT, "..", "images", "ly.png")
        file_inputs = tw_driver.find_elements("css selector", "input[type='file']")
        file_inputs[0].send_keys(os.path.abspath(cmo))
        file_inputs[1].send_keys(os.path.abspath(ly))
        bp.sleep(2)
        # 获奖类型
        bp.click(("xpath", "//*/span[text()='请选择获奖类型']"))
        bp.sleep(1)
        bp.click(("xpath", "//*/li[text()='先进个人']"))
        bp.sleep(1)
        # 获奖级别
        bp.click(("xpath", "//*/span[text()='请选择获奖级别']"))
        bp.sleep(2)
        bp.click(("xpath", "//*/li[text()='校级']"))
        bp.sleep(2)
        # 获奖时间
        bp.click(("css selector", "input[placeholder='获奖时间']"))
        bp.sleep(2)
        bp.click(("css selector", "span.ivu-date-picker-cells-cell.ivu-date-picker-cells-cell-today.ivu-date-picker-cells-focused"))
        bp.sleep(2)
        # 获奖项目/主办单位/等第
        bp.input_text(("css selector", "input[placeholder='请输入获奖项目']"), "天蛙综评写实记录自动化测试项目2018")
        bp.sleep(2)
        bp.input_text(("css selector", "input[placeholder='请输入主办单位']"), "自动化测试项目组2018")
        bp.input_text(("css selector", "input[placeholder='请输入获奖等第']"), "特等奖")
        # 发布
        bp.click(("xpath", "//*/span[text()='发布']"))
        bp.sleep(5)
        # 我的
        bp.click(("xpath", "//*/li[@id='1']"))
        bp.sleep(2)
        bp.click(("css selector", "div.upvote > div:nth-child(2) > img"))
        bp.sleep(2)
        bp.input_text(("css selector", "input[placeholder='评论']"), "荣誉成就自动化评论测试")
        bp.click(("css selector", "div.comment > button > span"))
        bp.sleep(3)
        # 删除
        action = ActionChains(tw_driver)
        action.move_to_element(tw_driver.find_element("css selector", "div.ivu-dropdown-rel > i")).perform()
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-main']/div/div[6]/div[3]/div[1]/div/div[1]/div/div[2]/div/div[2]/ul/li[2]"))
        bp.sleep(2)
        bp.click(("css selector", "button.ivu-btn.ivu-btn-primary.ivu-btn-large"))
        bp.sleep(5)
        # 退出
        bp.click(("css selector", "button.logout.ivu-btn.ivu-btn-text > span"))
        log.info("天蛙综评，写实记录-荣誉成就  测试通过！")
        bp.sleep(3)
        bp.quit()