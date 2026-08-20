# -*- coding: utf-8 -*-
"""
智慧校园-评教-学生评教 测试
对应 Python: school/ElatStudent.py
"""
import pytest

from config.config import SCHOOL_URL
from common.read_data import today
from pages.school.school_login_page import SchoolLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_elat_student")


@pytest.mark.school
class TestElatStudent:
    user_name_stu = "2023050102"
    password_stu = "123456"

    def test_student_elat(self, school_driver):
        login = SchoolLoginPage(school_driver, SCHOOL_URL)
        bp = BasePage(school_driver)
        if not login.login(self.user_name_stu, self.password_stu):
            return
        school_driver.get(SCHOOL_URL + "/apps/elat/index.html")
        bp.sleep(3)
        menus5 = school_driver.find_elements("css selector", "#sidebarNav li")
        menus5[2].click()
        bp.sleep(1)
        menus5[3].click()
        bp.sleep(1)
        school_driver.switch_to.frame(1)
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='table']/div/div[2]/table/tbody/tr/td[2]/a[1]"))
        bp.sleep(2)
        school_driver.switch_to.default_content()
        iframe1 = school_driver.find_element("xpath", "//*/iframe[@allowtransparency='true']")
        school_driver.switch_to.frame(iframe1)
        bp.sleep(2)
        # 默认给分
        bp.click(("xpath", "//*[@id='default']"))
        bp.sleep(2)
        # 评星打分
        bp.click(("xpath", "//*[@id='formCopyGrade']/div[1]/div/div/div/a[7]/i"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='formSubmitcopyGrade']"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='gradeFormId']/div[3]/button[1]"))
        bp.sleep(1)
        message4 = bp.get_text_by_wait(("xpath", "//*/div[@type='dialog']/div"))
        if message4 == "操作成功":
            print("智慧校园-评教-学生评教,测试通过 ！")
            bp.sleep(3)
            bp.quit()
        else:
            raise AssertionError("智慧校园-评教-学生评教,测试失败！" + message4)