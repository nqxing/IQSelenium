# -*- coding: utf-8 -*-
"""
天蛙综评-学分模块-学分的查询 测试
对应 Python: CreditCx.py
"""
import pytest

from config.config import TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_credit")


@pytest.mark.tw
class TestCreditCx:
    def test_credit_query(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        login.login_pc_by_url(TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD)
        # 打开学分模块
        tw_driver.get(TW_PC_URL + "/#/app/index?moduleId=11&moduleName=学分模块")
        bp.sleep(2)
        # 点击学分查询
        bp.is_visible(("xpath", "//*/*[@id='app']/div/div[2]/div/ul/li[3]")).click()
        bp.sleep(2)
        # 批量导出
        bp.is_visible(("xpath", "//*/span[text()='导出']")).click()
        bp.is_visible(("xpath", "//*[@id='layout-content-main']/div/div[3]/div/div/div/div[2]/form/div[1]/div/div/div/div[1]/div/span")).click()
        bp.is_visible(("xpath", "//*/label[contains(text(), '高一')]")).click()
        bp.is_visible(("xpath", "//*/div[text()='批量导出']")).click()
        bp.sleep(2)
        bp.is_visible(("xpath", "//*/form[@autocomplete='off']/div[2]/button[1]/span")).click()
        bp.sleep(1)
        # 单个导出
        bp.is_visible(("xpath", "//*/input[@placeholder='学生姓名']")).send_keys("张小明")
        bp.is_visible(("xpath", "//*/span[text()='搜索']")).click()
        bp.is_visible(("xpath", "//*/a[text()='查看']")).click()
        bp.sleep(1)
        bp.is_visible(("xpath", "//*/button[@type='button']/span")).click()
        log.info("程序执行完毕~~请在浏览器查看附件是否下载完成")