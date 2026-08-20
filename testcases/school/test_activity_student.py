# -*- coding: utf-8 -*-
"""
智慧校园-活动评价-学生活动报名 测试
对应 Python: school/ActivityStudent.py
"""
import pytest

from config.config import SCHOOL_URL
from pages.school.school_login_page import SchoolLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_activity_student")


@pytest.mark.school
class TestActivityStudent:
    def test_student_signup(self, school_driver):
        login = SchoolLoginPage(school_driver, SCHOOL_URL)
        bp = BasePage(school_driver)
        if not login.login("2023050101", "123456"):
            return
        # 打开活动课程
        school_driver.get(SCHOOL_URL + "/apps/activity/index.html")
        bp.sleep(2)
        menus4 = school_driver.find_elements("css selector", "li.noChildModule")
        menus4[0].click()
        bp.sleep(1)
        school_driver.switch_to.frame(1)
        bp.sleep(2)
        bp.click(("id", "masterCampus"))
        bp.sleep(2)
        school_driver.switch_to.frame("layui-layer-iframe1")
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='mjdsActivity']/div[2]/div"))
        bp.sleep(1)
        school_driver.switch_to.default_content()
        iframe2 = school_driver.find_element("xpath", "//*/iframe[@data-tab-id='150559']")
        school_driver.switch_to.frame(iframe2)
        message = bp.get_text_by_wait(("xpath", "//*/div[@type='dialog']/div"))
        if message == "操作成功":
            print("报名成功~~")
            print("智慧校园-活动课程测试通过~~")
            bp.sleep(3)
            bp.quit()
        else:
            raise AssertionError("智慧校园-活动课程测试失败," + message)