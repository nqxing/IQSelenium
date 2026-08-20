# -*- coding: utf-8 -*-
"""
智慧校园-选课排课-自动化学生选课 (多学生) 测试
对应 Python: school/CourseXk.py
"""
import os
import pytest

from config.config import DATA_DIR, PROJECT_ROOT
from common.base_page import BasePage
from common.read_data import today
from common.logger import get_logger

log = get_logger("test_course_xk")


@pytest.mark.school
@pytest.mark.slow
class TestCourseXk:
    # 选课学生人数
    stunum = 3
    # 选课模式 (1时间优先 2选课点 3平行志愿)
    CvSetting = 1
    # 要选的课程 (年级+课程名+班级)
    course = ["七年级高中课程(2)班"]
    # 选课点 (选课点模式使用)
    num = ["99", "69", "100"]

    LOGIN_URL = "http://sso-dev.example.com/login?flag=forward"
    XK_URL = "http://school-dev.example.com/apps/hall/index_default.html"

    def test_course_xk(self):
        from selenium import webdriver
        driver = webdriver.Chrome()
        bp = BasePage(driver)
        driver.maximize_window()
        driver.implicitly_wait(8)
        try:
            for i in range(self.stunum):
                driver.get(self.LOGIN_URL)
                self.login_one(driver, bp, i)
                if self.CvSetting == 1:
                    self.time_course(driver, bp, i)
                elif self.CvSetting == 2:
                    self.point_course(driver, bp, i)
                elif self.CvSetting == 3:
                    self.parallel_course(driver, bp, i)
                print("-----------------------")
                # 退出登录
                driver.get(self.XK_URL)
                bp.sleep(2)
                user = driver.find_element("id", "userName")
                from selenium.webdriver.common.action_chains import ActionChains
                ActionChains(driver).move_to_element(user).perform()
                bp.is_visible(("id", "logout")).click()
                bp.sleep(1)
            print("本次选课任务执行完毕~~")
        finally:
            driver.quit()

    def login_one(self, driver, bp, i):
        accounts = self.read_accounts()
        user_name = accounts[i][0]
        pwd = accounts[i][1]
        driver.find_element("name", "userName").send_keys(user_name)
        driver.find_element("name", "userPwd").send_keys(pwd)
        driver.find_element("id", "loginBtn").click()
        bp.sleep(3)
        # 获取学生姓名
        name = driver.execute_script('return document.getElementById("userName").innerHTML;')
        print("学生【{0}】，登录成功！".format(name))
        driver.get("http://school-dev.example.com/apps/course/index.html")
        bp.sleep(1)

    def read_accounts(self):
        """读取 test.xlsx 前 stunum 行账号密码"""
        import openpyxl
        from config.config import FILE_TEST_XLSX
        wb = openpyxl.load_workbook(FILE_TEST_XLSX)
        ws = wb.worksheets[0]
        accounts = []
        for r in range(self.stunum):
            acc = ws.cell(row=r + 1, column=1).value
            pwd = ws.cell(row=r + 1, column=2).value
            accounts.append((str(int(acc)), str(int(pwd))))
        return accounts

    def write_result(self, i, name, mode, result):
        """将选课结果写回 test.xlsx"""
        import openpyxl
        from config.config import FILE_TEST_XLSX
        wb = openpyxl.load_workbook(FILE_TEST_XLSX)
        ws = wb.worksheets[0]
        ws.cell(row=i + 1, column=3, value=name)
        ws.cell(row=i + 1, column=4, value=mode)
        ws.cell(row=i + 1, column=5, value=result)
        wb.save(FILE_TEST_XLSX)

    def save_fail_shot(self, driver, i, name, before, after):
        fp_dir = os.path.join(PROJECT_ROOT, "..", "Screenshots")
        if not os.path.exists(fp_dir):
            os.makedirs(fp_dir)
        ts = today().replace("-", "")
        if before:
            driver.save_screenshot(os.path.join(fp_dir, "[1]{0}_选课失败截图(未选前)_{1}.png".format(
                name if name else "student", ts)))
        if after:
            driver.save_screenshot(os.path.join(fp_dir, "[1]{0}_选课失败截图(已选后)_{1}.png".format(
                name if name else "student", ts)))

    def time_course(self, driver, bp, i):
        driver.find_element("xpath", "//*/li[@data-id='50302']").click()
        bp.sleep(2)
        driver.find_element("xpath", "//*/li[@data-id='50311']").click()
        bp.sleep(3)
        driver.switch_to.frame(1)
        x = driver.execute_script('return document.querySelectorAll(".table>tbody>tr").length;')
        name = ""
        for course in self.course:
            for r in range(int(x)):
                driver.execute_script(
                    'window.str=document.querySelectorAll(".table>tbody>tr");'
                    'window.str1 = str[{0}].getElementsByTagName("td")[2].innerHTML;'.format(r))
                set_name = driver.execute_script("return window.str1;")
                if set_name == course:
                    driver.execute_script(
                        'var str2 = str[{0}].getElementsByTagName("td")[7];'
                        'window.str3 = str2.getElementsByTagName("label")[0];'.format(r))
                    el = driver.execute_script("return window.str3;")
                    el.click()
                    bp.sleep(1)
                    msg_el = driver.find_element("xpath", "//*/input[@data-classname='{0}']".format(course))
                    if msg_el.is_selected():
                        print("{0}，勾选成功！".format(course))
                    else:
                        dialog = driver.find_element("xpath", "//*/div[@type='dialog']").text
                        print("{0}，勾选失败！{1}".format(course, dialog))
        driver.find_element("xpath", "//*/button[text()='确定']").click()
        driver.switch_to.default_content()
        bp.sleep(2)
        driver.find_element("xpath", "//*/a[text()='确定']").click()
        bp.sleep(2)
        name = driver.execute_script('return document.getElementById("userName").innerHTML;')
        try:
            msg = driver.find_element("xpath", "//*/div[text()='选课成功']").text
            if msg == "选课成功":
                print("{0}，选课成功！".format(name))
                self.write_result(i, name, "时间优先", "选课成功")
        except Exception:
            print("{0}，选课失败，请在文件夹Screenshots查看失败截图！".format(name))
            self.write_result(i, name, "时间优先", "选课失败，请在文件夹Screenshots查看失败截图")

    def point_course(self, driver, bp, i):
        driver.find_element("xpath", "//*/li[@data-id='50278']").click()
        bp.sleep(2)
        driver.find_element("xpath", "//*/li[@data-id='50329']").click()
        bp.sleep(3)
        driver.switch_to.frame(1)
        x = driver.execute_script('return document.querySelectorAll(".default-tbody>tr").length;')
        name = ""
        for j in range(len(self.course)):
            for r in range(int(x)):
                driver.execute_script(
                    'window.str=document.querySelectorAll(".default-tbody>tr");'
                    'window.str1 = str[{0}].getElementsByTagName("td")[3].innerHTML;'.format(r))
                set_name = driver.execute_script("return window.str1;")
                if set_name == self.course[j]:
                    driver.execute_script(
                        'var str2 = str[{0}].getElementsByTagName("td")[9];'
                        'window.str3 = str2.getElementsByTagName("input")[0];'.format(r))
                    inp = driver.execute_script("return window.str3;")
                    inp.clear()
                    inp.send_keys(self.num[j])
                    print("已在{0}投入了{1}选课点！".format(self.course[j], self.num[j]))
        driver.find_element("xpath", "//*/button[text()='提交']").click()
        driver.switch_to.default_content()
        name = driver.execute_script('return document.getElementById("userName").innerHTML;')
        try:
            bp.sleep(5)
            msg = driver.find_element("xpath", "//*[@id='selectCourseDialog']/div/p").text
            if msg == "选课结果已提交":
                print("{0}，选课结果提交成功！".format(name))
                self.write_result(i, name, "选课点", "提交成功")
        except Exception:
            print("{0}，提交失败，请在文件夹Screenshots查看失败截图！".format(name))
            self.write_result(i, name, "选课点", "提交失败，请在文件夹Screenshots查看失败截图")

    def parallel_course(self, driver, bp, i):
        driver.find_element("xpath", "//*/li[@data-id='50370']").click()
        bp.sleep(2)
        driver.find_element("xpath", "//*/li[@data-id='50407']").click()
        bp.sleep(3)
        driver.switch_to.frame(1)
        x = driver.execute_script('return document.querySelectorAll(".default-tbody>tr").length;')
        name = ""
        total = 0
        for j in range(len(self.course)):
            for r in range(int(x)):
                driver.execute_script(
                    'window.str=document.querySelectorAll(".default-tbody>tr");'
                    'window.str1 = str[{0}].getElementsByTagName("td")[3].innerHTML;'.format(r))
                set_name = driver.execute_script("return window.str1;")
                if set_name == self.course[j]:
                    driver.execute_script(
                        'var str2 = str[{0}].getElementsByTagName("td")[8];'
                        'window.str3 = str2.getElementsByTagName("button")[0];'.format(r))
                    btn = driver.execute_script("return window.str3;")
                    btn.click()
                    bp.sleep(2)
                    tr = r + 1
                    s = driver.find_element(
                        "xpath", "//*/*[@id='table']/div/div[2]/table/tbody/tr[{0}]/td[9]/button".format(tr)).text
                    k = j + 1
                    if s == "第{0}志愿".format(k):
                        print("{0}，已设置为第{1}志愿！".format(self.course[j], k))
                        total += 1
                    else:
                        print("{0}，未能正常设置志愿！".format(self.course[j]))
        name = driver.execute_script('return document.getElementById("userName").innerHTML;')
        if total == len(self.course):
            print("{0}，选课成功！".format(name))
            self.write_result(i, name, "平行志愿", "选课成功")
        else:
            print("{0}，未能正常选课，请在文件夹Screenshots查看失败截图！".format(name))
            self.write_result(i, name, "平行志愿", "未能正常选课，请在文件夹Screenshots查看选课截图")