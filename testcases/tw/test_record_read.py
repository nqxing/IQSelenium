# -*- coding: utf-8 -*-
"""
天蛙综评-写实记录-阅读记录 测试
对应 Python: RecordRead.py
"""
import os
import pytest
from selenium.webdriver.common.action_chains import ActionChains

from config.config import (TW_PC_URL, TW_USER_STUDENT2, TW_PASSWORD, PROJECT_ROOT,
                           READ_ISBN)
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_record_read")


@pytest.mark.tw
class TestRecordRead:
    def test_read(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        login.login_pc(TW_PC_URL, TW_USER_STUDENT2, TW_PASSWORD)
        bp.click(("css selector", "div.rt_btn > button"))
        bp.sleep(2)
        bp.click(("css selector", "div.recordTypeItem > img[src='/static/img/readRecord.f17b39c.png']"))
        bp.sleep(2)
        bp.input_text(("css selector", "textarea[placeholder='请输入阅读笔记']"), "wenming的阅读笔记+自动化测试使用2018")
        bp.sleep(2)
        # 上传图书图片
        bpdsn = os.path.join(PROJECT_ROOT, "..", "images", "bpdsn.jpg")
        tw_driver.find_elements("css selector", "input[type='file']")[0].send_keys(os.path.abspath(bpdsn))
        bp.sleep(2)
        # 添加书籍
        bp.click(("xpath", "//*/div[text()='添加书籍']"))
        bp.sleep(3)
        bp.input_text(("css selector", "input.ivu-input.ivu-input-default.ivu-input"), READ_ISBN)
        bp.click(("xpath", "//*/span[text()='搜索']"))
        bp.sleep(2)
        bp.click(("xpath", "//*/div[text()='人文科学']"))
        # 发布
        bp.click(("xpath", "//*/span[text()='发布']"))
        bp.sleep(5)
        # 我的
        bp.click(("xpath", "//*/li[@id='1']"))
        bp.sleep(2)
        bp.click(("css selector", "div.upvote > div:nth-child(2) > img"))
        bp.sleep(2)
        bp.input_text(("css selector", "input[placeholder='评论']"), "阅读记录自动化评论测试")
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
        log.info("天蛙综评，写实记录-阅读记录  测试通过！")
        bp.sleep(3)
        bp.quit()