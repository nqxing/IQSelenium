# -*- coding: utf-8 -*-
"""
智慧校园-选课排课-自动化学生选课 (时间优先-单学生) 测试
对应 Python: school/CourseXk1.py
"""
import os
import pytest

from config.config import DATA_DIR, PROJECT_ROOT
from pages.school.school_login_page import SchoolLoginPage
from common.base_page import BasePage
from common.read_data import read_txt_lines
from common.logger import get_logger

log = get_logger("test_course_xk1")


@pytest.mark.school
@pytest.mark.slow
class TestCourseXk1:
    url = "http://school-test.example.com"

    def test_xk1(self, school_driver):
        login = SchoolLoginPage(school_driver, self.url)
        bp = BasePage(school_driver)
        if not login.login(self.get_account(), "Demo@2024"):
            return
        school_driver.get(self.url + "/apps/course/index.html")
        bp.sleep(1)
        bp.click(("xpath", "//*/li[@data-name='时间优先选课']"))
        bp.click(("xpath", "//*/li[@data-name='学生选课']"))
        bp.sleep(3)
        school_driver.switch_to.frame(1)
        # 读取课程清单文件 1.txt
        names = read_txt_lines(os.path.join(DATA_DIR, "1.txt"))
        for s in names:
            bp.sleep(1)
            school_driver.find_element("xpath", "//*/input[@data-classname='{0}']/../span".format(s)).click()
            bp.sleep(1)
            msg_el = school_driver.find_element("xpath", "//*/input[@data-classname='{0}']".format(s))
            if msg_el.is_selected():
                print("{0}，勾选成功！".format(s))
            else:
                dialog = school_driver.find_element("xpath", "//*/div[@type='dialog']").text
                print("{0}，勾选失败！{1}".format(s, dialog))
        school_driver.find_element("xpath", "//*/button[text()='确定']").click()
        school_driver.switch_to.default_content()
        bp.sleep(2)
        school_driver.find_element("xpath", "//*/a[text()='确定']").click()
        bp.sleep(4)
        try:
            msg = school_driver.find_element(
                "xpath", "//*/div[@id='selectCourseDialog']/div/p[text()='选课成功']").text
            if msg == "选课成功":
                print("选课成功！")
                self.write_result("时间优先", "选课成功")
        except Exception:
            print("选课失败，请在文件夹Screenshots查看失败截图！")
            self.write_result("时间优先", "选课失败，请在文件夹Screenshots查看失败截图")
        bp.quit()

    def get_account(self):
        """读 test.xlsx 第1行账号"""
        from common.read_data import read_test_xlsx
        from config.config import FILE_TEST_XLSX
        return read_test_xlsx(FILE_TEST_XLSX, row=0, cols=[0])[0]

    def write_result(self, mode, result):
        from common.read_data import write_test_xlsx
        from config.config import FILE_TEST_XLSX
        write_test_xlsx(FILE_TEST_XLSX, ["", mode, result], row=0)