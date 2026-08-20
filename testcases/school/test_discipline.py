# -*- coding: utf-8 -*-
"""
智慧校园-行为规范 测试
对应 Python: school/Discipline.py
"""
import pytest

from config.config import SCHOOL_URL
from common.read_data import today
from pages.school.school_login_page import SchoolLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_discipline")


@pytest.mark.school
class TestDiscipline:
    user_name = "teacher_cai"
    password = "123456"

    def test_discipline(self, school_driver):
        login = SchoolLoginPage(school_driver, SCHOOL_URL)
        bp = BasePage(school_driver)
        if not login.login(self.user_name, self.password):
            return
        school_driver.get(SCHOOL_URL + "/apps/growthRecord/index.html")
        bp.sleep(3)
        menus5 = school_driver.find_elements("css selector", "#sidebarNav li")
        menus5[10].click()
        bp.sleep(1)
        menus5[15].click()
        bp.sleep(1)
        school_driver.switch_to.frame(1)
        bp.sleep(2)
        # 新增
        bp.click(("xpath", "//*[@id='table']/div/div[3]/div[1]/a[2]"))
        bp.sleep(2)
        school_driver.switch_to.default_content()
        # 输入姓名并查询
        bp.input_text(("xpath", "//*[@id='form-context']/div[1]/div/div/input"), "陈小梦")
        bp.click(("xpath", "//*[@id='getStudentSearchBtn']"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='aminClassId']/div[1]"))
        bp.sleep(2)
        # 行为日期
        bp.input_text(("xpath", "//*[@id='test1']"), today())
        # 行为类型
        bp.click(("xpath", "//*[@id='getDetail']/tr/td[1]/label"))
        bp.sleep(2)
        # 提交
        bp.click(("xpath", "//*[@id='formId']/div[2]/div/button[1]"))
        bp.sleep(1)
        message3 = bp.get_text_by_wait(("xpath", "//*/div[@type='dialog']/div"))
        if message3 == "操作成功":
            print("智慧校园，行为规范  测试通过！")
            bp.sleep(5)
            bp.quit()
        else:
            raise AssertionError("智慧校园，行为规范  测试失败，" + message3)