# -*- coding: utf-8 -*-
"""
天蛙综评App端，写实记录-成长记录 测试
对应 Python: RecordGrowthApp.py
"""
import pytest

from config.config import TW_APP_URL, TW_USER_STUDENT2, TW_PASSWORD
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_record_growth_app")


@pytest.mark.tw
class TestRecordGrowthApp:
    def test_growth_app(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        tw_driver.set_window_size(400, 1050)
        login.login_app(TW_APP_URL, TW_USER_STUDENT2, TW_PASSWORD)
        # 写实记录
        bp.click(("xpath", "//*[@id='app']/div/div[1]/div/div[1]/header/a[1]/i"))
        bp.sleep(2)
        bp.click(("css selector", "img[src='/static/img/icon-growUp.84be84d.png']"))
        bp.sleep(3)
        bp.input_text(("css selector", "textarea[placeholder='请输入写实记录']"), "wenming APP端成长记录自动化测试2018")
        bp.sleep(2)
        bp.click(("css selector", "div.wechat-form-val.weui-flex__item.placeholder"))
        bp.sleep(2)
        bp.click(("xpath", "/html/body/div[3]/div[2]/div[2]/div/div[2]"))
        bp.click(("id", "weui-picker-confirm"))
        bp.sleep(3)
        bp.click(("css selector", "a.pull-right"))
        bp.sleep(3)
        bp.click(("css selector", "i.weui-tabbar__icon.ico_discover"))
        bp.sleep(2)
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
        log.info("天蛙综评App端，写实记录-成长记录  测试通过！")
        bp.sleep(3)
        bp.quit()