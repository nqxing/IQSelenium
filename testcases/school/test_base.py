# -*- coding: utf-8 -*-
"""
智慧校园-基础信息-人员管理 测试
对应 Python: school/Base.py
"""
import pytest

from config.config import SCHOOL_URL, SCHOOL_EDUCATION_NUMBER, SCHOOL_STUDENT_NUMBER
from pages.school.school_login_page import SchoolLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_base")


@pytest.mark.school
class TestBase:
    education_number = SCHOOL_EDUCATION_NUMBER
    student_number = SCHOOL_STUDENT_NUMBER
    name = "姓名007"
    mobile = "13000000001"

    def test_personnel_management(self, school_driver):
        login = SchoolLoginPage(school_driver, SCHOOL_URL)
        bp = BasePage(school_driver)
        if not login.login("admin", "123456"):
            return
        # 打开人员管理
        school_driver.get("http://base-test.example.com/admin/main.do")
        bp.sleep(2)
        bp.click(("id", "50274"))
        bp.sleep(2)
        bp.click(("id", "50277"))
        bp.sleep(2)
        school_driver.switch_to.frame("tab-contentiframe50277")
        bp.sleep(2)
        # 点击新增人员
        menus4 = school_driver.find_elements("css selector", "#operation-btn-group a")
        menus4[0].click()
        bp.sleep(2)
        bp.input_text(("name", "educationNumber"), self.education_number)
        bp.input_text(("css selector", ".modal-dialog input[name='studentNumber']"), self.student_number)
        bp.input_text(("css selector", ".modal-dialog input[name='name']"), self.name)
        bp.input_text(("name", "mobilePhone"), self.mobile)
        bp.input_text(("name", "realNamePinyin"), "realNamePinyin")
        bp.input_text(("name", "idCardNumber"), "310101199001012333")
        bp.input_text(("name", "country"), "china")
        bp.input_text(("name", "nativePlace"), "籍贯")
        # 入学时间 - 移除 readonly
        bp.remove_readonly_by_name("enrollmentYear")
        bp.input_text(("name", "enrollmentYear"), "2018-01-01")
        bp.input_text(("name", "national"), "汉族")
        bp.input_text(("name", "seatNumber"), "1001")
        bp.sleep(2)
        bp.click(("id", "add-msg"))
        bp.sleep(1)
        # 提示
        message2 = bp.get_text_by_wait(("xpath", "//*/h4/b"))
        if message2 == "添加成功":
            print("新增学生成功!")
            bp.sleep(2)
            # 删除学生
            bp.input_text(("id", "studentNumber"), self.student_number)
            bp.sleep(2)
            bp.click(("id", "search-region-submit"))
            bp.sleep(2)
            bp.click(("xpath", "//*[@id='table-model-body']/tr/td[3]/div/a[3]"))
            bp.sleep(1)
            bp.click(("xpath", "//*[@id='table-msg-list-delect-submin']"))
            bp.sleep(1)
            btexts = school_driver.find_elements("xpath", "//*/h4/b")
            bp.sleep(1)
            message3 = btexts[1].text
            if message3 == "删除成功":
                print("删除学生成功!")
                log.info("智慧校园-基础信息-人员管理, 测试通过！")
                bp.sleep(2)
                bp.quit()
            else:
                print("删除学生失败，{0}".format(message3))
                raise AssertionError("删除学生失败，" + message3)
        else:
            print("新增学生失败，{0}".format(message2))
            raise AssertionError("新增学生失败，" + message2)