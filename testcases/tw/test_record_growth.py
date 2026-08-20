# -*- coding: utf-8 -*-
"""
天蛙综评-写实记录-成长记录 测试
对应 Python: RecordGrowth.py
"""
import pytest

from config.config import TW_PC_URL, TW_USER_STUDENT2, TW_PASSWORD
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_record_growth")


@pytest.mark.tw
class TestRecordGrowth:
    def test_growth(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        login.login_pc(TW_PC_URL, TW_USER_STUDENT2, TW_PASSWORD)
        # 点击 写实记录
        bp.click(("css selector", "div.rt_btn > button"))
        bp.sleep(2)
        # 选择发布成长记录
        bp.click(("css selector", "div.recordTypeItem > img[src='/static/img/growthRecord.3052239.png']"))
        # 输入成长记录内容
        bp.input_text(("css selector", "textarea[placeholder='请输入成长记录']"), "自动化测试-发布成长记录2018")
        bp.sleep(2)
        # 选择标签
        bp.click(("xpath", "//*/div[text()='志愿者服务']"))
        # 发布
        bp.click(("xpath", "//*/span[text()='发布']"))
        bp.sleep(2)
        # 点击我的
        bp.click(("xpath", "//*/li[@id='1']"))
        bp.sleep(2)
        # 点赞
        bp.click(("css selector", "div.upvote > div:nth-child(2) > img"))
        bp.sleep(2)
        # 评论
        bp.input_text(("css selector", "input[placeholder='评论']"), "成长记录自动化评论测试")
        bp.click(("css selector", "div.comment > button > span"))
        bp.sleep(2)
        # 删除
        bp.click(("css selector", "div.handle > div > div.ivu-dropdown-rel > i"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-main']/div/div[6]/div[3]/div[1]/div/div[1]/div/div[2]/div/div[2]/ul/li[2]"))
        bp.sleep(2)
        bp.click(("css selector", "button.ivu-btn.ivu-btn-primary.ivu-btn-large"))
        bp.sleep(5)
        # 退出
        bp.click(("css selector", "button.logout.ivu-btn.ivu-btn-text > span"))
        log.info("天蛙综评，写实记录-成长记录  测试通过！")
        bp.sleep(3)
        bp.quit()