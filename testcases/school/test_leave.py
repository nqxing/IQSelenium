# -*- coding: utf-8 -*-
"""
智慧校园-学生请假 测试
对应 Python: school/Leave.py
"""
import pytest

from config.config import SCHOOL_URL
from common.read_data import today_string2, today_string3
from pages.school.school_login_page import SchoolLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_leave")


@pytest.mark.school
class TestLeave:
    user_name = "2023050105"
    password = "123456"

    def test_leave(self, school_driver):
        login = SchoolLoginPage(school_driver, SCHOOL_URL)
        bp = BasePage(school_driver)
        if not login.login(self.user_name, self.password):
            return
        school_driver.get(SCHOOL_URL + "/apps/elat/index.html")
        bp.sleep(3)
        menus5 = school_driver.find_elements("css selector", "#sidebarNav li")
        menus5[1].click()
        bp.sleep(1)
        school_driver.switch_to.frame(1)
        bp.sleep(2)
        # 新增
        bp.click(("xpath", "//*[@id='table']/div/div[3]/div[1]/a[2]"))
        bp.sleep(2)
        school_driver.switch_to.default_content()
        iframe1 = school_driver.find_element("xpath", "//*/iframe[@allowtransparency='true']")
        school_driver.switch_to.frame(iframe1)
        bp.sleep(2)
        # 请假开始/结束时间
        bp.remove_readonly_by_id("beginTime")
        bp.input_text(("xpath", "//*[@id='beginTime']"), today_string2())
        bp.sleep(2)
        bp.remove_readonly_by_id("endTime")
        bp.input_text(("xpath", "//*[@id='endTime']"), today_string3())
        bp.sleep(2)
        bp.input_text(("xpath", "//*[@id='placeId']"), "你生病了，要请假一天")
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='postBtn']"))
        message = bp.get_text_by_wait(("xpath", "//*/div[@type='dialog']/div"))
        if message == "操作成功":
            print("智慧校园-学生请假申请成功，测试通过~~")
            bp.sleep(1)
            school_driver.switch_to.frame(1)
            bp.sleep(2)
            bp.click(("xpath", "//*[@id='table']/div/div[2]/table/tbody/tr[1]/td[3]/button[2]"))
            bp.sleep(1)
            school_driver.switch_to.default_content()
            bp.click(("xpath", "//*[@id='layui-layer2']/div[3]/a[1]"))
            bp.sleep(1)
            message1 = bp.get_text_by_wait(("xpath", "//*/div[@type='dialog']/div"))
            if message1 == "操作成功":
                print("智慧校园-学生请假单删除成功~~")
                bp.sleep(3)
                bp.quit()
            else:
                raise AssertionError("智慧校园-学生请假单删除失败，测试失败，" + message1)
        else:
            raise AssertionError("智慧校园-学生请假提交失败，测试失败，" + message)