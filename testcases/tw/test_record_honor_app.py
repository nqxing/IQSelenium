# -*- coding: utf-8 -*-
"""
天蛙综评App端，写实记录-荣誉成就 测试
对应 Python: RecordHonorApp.py
"""
import os
import pytest

from config.config import TW_APP_URL, TW_USER_STUDENT2, TW_PASSWORD, PROJECT_ROOT
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_record_honor_app")


@pytest.mark.tw
class TestRecordHonorApp:
    def test_honor_app(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        tw_driver.set_window_size(400, 1050)
        login.login_app(TW_APP_URL, TW_USER_STUDENT2, TW_PASSWORD)
        bp.click(("xpath", "//*[@id='app']/div/div[1]/div/div[1]/header/a[1]/i"))
        bp.sleep(2)
        bp.click(("css selector", "img[src='/static/img/icon-honor.07378e6.png']"))
        bp.sleep(2)
        bp.input_text(("css selector", "textarea[placeholder='请输入荣誉介绍']"), "wenming荣誉成就自动化测试介绍2018")
        bp.sleep(2)
        # 上传图片
        cmo = os.path.join(PROJECT_ROOT, "..", "images", "CMO.jpg")
        ly = os.path.join(PROJECT_ROOT, "..", "images", "ly.png")
        file_inputs = tw_driver.find_elements("css selector", "input[type='file']")
        file_inputs[0].send_keys(os.path.abspath(cmo))
        file_inputs[1].send_keys(os.path.abspath(ly))
        bp.sleep(3)
        bp.input_text(("css selector", "input[placeholder='请输入主办机构名称']"), "自动化测试主办单位")
        bp.sleep(2)
        bp.input_text(("css selector", "input[placeholder='请输入获奖项目名称']"), "自动化测试获奖项目")
        bp.input_text(("css selector", "input[placeholder='请输入名次、获奖等级']"), "特等奖")
        # 获奖时间
        bp.click(("xpath", "//*/div[text()='获奖时间']"))
        bp.sleep(2)
        bp.click(("id", "weui-picker-confirm"))
        bp.sleep(3)
        # 获奖类型
        bp.click(("xpath", "//*/div[text()='请选择获奖类型']"))
        bp.sleep(2)
        bp.click(("id", "weui-picker-confirm"))
        bp.sleep(3)
        # 获奖级别
        bp.click(("xpath", "//*/div[text()='请选择获奖级别']"))
        bp.sleep(2)
        bp.click(("id", "weui-picker-confirm"))
        bp.sleep(3)
        # 发送
        bp.click(("css selector", "a.pull-right"))
        bp.sleep(2)
        # 发现页
        tw_driver.get(TW_APP_URL + "#/ihome/find?tabId=2")
        bp.sleep(3)
        bp.click(("css selector", "img[src='https://fs.example.com/group1/M00/00/61/rBKYPloSvXeAbgRzAAANIkyVxMc742.png']"))
        bp.sleep(3)
        bp.click(("css selector", "i.ico_abulous"))
        bp.sleep(3)
        bp.click(("css selector", "i.ico_comment"))
        bp.sleep(3)
        bp.input_text(("css selector", "textarea[placeholder='输入评语']"), "wenming自动化测试评论2018")
        bp.click(("css selector", "a.pull-right"))
        bp.sleep(3)
        # 删除
        elements = tw_driver.find_elements("css selector", "span.fa.fa-angle-down")
        elements[1].click()
        bp.sleep(3)
        bp.click(("css selector", "div.weui-actionsheet__menu > div:nth-child(2)"))
        bp.sleep(3)
        bp.click(("css selector", "a.weui-dialog__btn.weui-dialog__btn_primary"))
        bp.sleep(2)
        # 我的 - 退出
        tw_driver.get(TW_APP_URL + "/#/ihome/mine?tabId=4")
        bp.sleep(3)
        bp.click(("css selector", "a.weui-btn.but"))
        bp.sleep(2)
        bp.click(("css selector", "a.weui-dialog__btn.weui-dialog__btn_primary"))
        log.info("天蛙综评App端，写实记录-荣誉成就  测试通过！")
        bp.sleep(3)
        bp.quit()