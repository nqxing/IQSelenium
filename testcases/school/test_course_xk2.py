# -*- coding: utf-8 -*-
"""
智慧校园-选课排课-自动化学生选课 (选课点-单学生) 测试
对应 Python: school/CourseXk2.py
"""
import os
import pytest

from config.config import DATA_DIR, PROJECT_ROOT
from pages.school.school_login_page import SchoolLoginPage
from common.base_page import BasePage
from common.read_data import read_txt_lines
from common.logger import get_logger

log = get_logger("test_course_xk2")


@pytest.mark.school
@pytest.mark.slow
class TestCourseXk2:
    url = "http://school-test.example.com"

    def test_xk2(self, school_driver):
        login = SchoolLoginPage(school_driver, self.url)
        bp = BasePage(school_driver)
        if not login.login(self.get_account(), "123456"):
            return
        school_driver.get(self.url + "/apps/course/index.html")
        bp.sleep(1)
        bp.click(("xpath", "//*/li[@data-id='50278']"))
        bp.sleep(2)
        bp.click(("xpath", "//*/li[@data-id='50329']"))
        bp.sleep(3)
        school_driver.switch_to.frame(1)
        x = school_driver.execute_script('return document.querySelectorAll(".default-tbody>tr").length;')
        names = read_txt_lines(os.path.join(DATA_DIR, "2.txt"))
        for s in names:
            for i in range(int(x)):
                school_driver.execute_script(
                    'window.str=document.querySelectorAll(".default-tbody>tr");'
                    'window.str1 = str[{0}].getElementsByTagName("td")[3].innerHTML;'.format(i))
                set_name = school_driver.execute_script("return window.str1;")
                if set_name == s:
                    school_driver.execute_script(
                        'var str2 = str[{0}].getElementsByTagName("td")[9];'
                        'window.str3 = str2.getElementsByTagName("input")[0];'.format(i))
                    inp = school_driver.execute_script("return window.str3;")
                    inp.clear()
                    inp.send_keys("88")
                    print("已在{0}投入了88选课点！".format(s))
        school_driver.find_element("xpath", "//*/button[text()='提交']").click()
        school_driver.switch_to.default_content()
        try:
            bp.sleep(5)
            msg = school_driver.find_element("xpath", "//*[@id='selectCourseDialog']/div/p").text
            if msg == "选课结果已提交":
                print("选课结果提交成功！")
                self.write_result("选课点", "提交成功")
        except Exception:
            print("提交失败，请在文件夹Screenshots查看失败截图！")
            self.write_result("选课点", "提交失败，请在文件夹Screenshots查看失败截图")
        bp.quit()

    def get_account(self):
        from common.read_data import read_test_xlsx
        from config.config import FILE_TEST_XLSX
        return read_test_xlsx(FILE_TEST_XLSX, row=0, cols=[0])[0]

    def write_result(self, mode, result):
        from common.read_data import write_test_xlsx
        from config.config import FILE_TEST_XLSX
        write_test_xlsx(FILE_TEST_XLSX, ["", mode, result], row=0)