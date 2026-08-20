# -*- coding: utf-8 -*-
"""
天蛙综评App端, 写实记录 测试
对应 Python: RecordApp.py
"""
import os
import pytest

from config.config import TW_APP_URL, TW_USER_STUDENT, TW_PASSWORD, PROJECT_ROOT
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_record_app")


@pytest.mark.tw
class TestRecordApp:
    def test_record_app(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        tw_driver.set_window_size(400, 850)
        # 学生 APP 登录
        login.login_mobile(TW_APP_URL + "/mobile/stuCourse/index.html", TW_USER_STUDENT1, TW_PASSWORD)
        # 点击发现
        bp.click(("xpath", "//*[@id='app']/div/div[2]/div[2]"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='app']/div/div[1]/div/div[2]/div/div[8]/div[1]/img"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='editBtn']"))
        bp.sleep(1)
        bp.input_text(("xpath", "//*[@id='weui-input']"), " 20250102 写实记录内容")
        bp.sleep(1)
        img = os.path.join(PROJECT_ROOT, "..", "images", "ly.png")
        tw_driver.find_element("xpath", "//*[@id='uploaderCustomInput']").send_keys(os.path.abspath(img))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='labelName']"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='weui-picker-confirm']"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='isHonor']"))
        bp.sleep(1)
        bp.click(("xpath", "/html/body/div[3]/div[2]/div[1]/div[1]"))
        bp.sleep(1)
        # 获奖信息
        bp.click(("xpath", "//*[@id='typeName']"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='weui-picker-confirm']"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='attention']"))
        bp.sleep(1)
        bp.input_text(("xpath", "//*[@id='weui-input']"), "锐达互动科技有限公司")
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='saveBtn']"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='levelName']"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='weui-picker-confirm']"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='title']"))
        bp.sleep(1)
        bp.input_text(("xpath", "//*[@id='weui-input']"), "软件开发")
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='saveBtn']"))
        bp.sleep(1)
        tw_driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='orderName']"))
        bp.sleep(1)
        bp.input_text(("xpath", "//*[@id='weui-input']"), "三等奖")
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='saveBtn']"))
        bp.sleep(1)
        tw_driver.find_element("xpath", "//*[@id='uploaderInput']/input").send_keys(os.path.abspath(img))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='saveBtn']"))
        bp.sleep(5)
        # 点赞
        bp.click(("xpath", "//*[@id='leftData']/div[1]/p/i[1]"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='leftData']/div[1]/div[5]"))
        bp.sleep(2)
        bp.input_text(("xpath", "//*[@id='weui-input']"), "我要评论一下,20250102 ")
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='saveBtnComment']"))
        bp.sleep(5)
        # 删除
        bp.click(("xpath", "//*[@id='leftData']/div[1]/div[1]/span[2]"))
        bp.sleep(1)
        bp.click(("xpath", "/html/body/div[7]/div[2]/div[1]/div[2]"))
        bp.sleep(1)
        log.info("天蛙综评，写实记录， 测试通过！")
        bp.sleep(5)
        bp.quit()