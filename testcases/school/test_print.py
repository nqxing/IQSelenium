# -*- coding: utf-8 -*-
"""
智慧校园-文印管理-自动化新建、审核、打印 测试
对应 Python: school/Print.py
"""
import os
import time
import subprocess
import pytest

from selenium.webdriver.common.by import By

from config.config import SCHOOL_URL, PROJECT_ROOT
from common.read_data import today_string5
from pages.school.school_login_page import SchoolLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_print")


@pytest.mark.school
@pytest.mark.slow
class TestPrint:
    url = SCHOOL_URL
    subject = "高一物理"
    subject_name = "高一物理打印组" + today_string5()
    lead_user = ["贾老师", "蔡老师2"]
    group_user = ["贾老师", "蔡老师"]
    paper_num = "5000"
    apply_file_name = "物理打印文件!"
    print_count = "100"
    paper_count = "100"
    stamp_id = "1104"

    def test_print(self, school_driver):
        login = SchoolLoginPage(school_driver, self.url)
        bp = BasePage(school_driver)
        if not login.login("teacher_jia", "123456"):
            return
        school_driver.get(self.url + "/apps/print/index.html")
        bp.sleep(2)
        # 学科组维护
        bp.click(("xpath", "//*/li[@data-id='150665']"))
        bp.sleep(2)
        iframe = school_driver.find_element("xpath", "//*/iframe[@data-tab-id='150665']")
        school_driver.switch_to.frame(iframe)
        bp.click(("xpath", "//*/a[@title='添加']"))
        bp.sleep(1)
        school_driver.switch_to.default_content()
        bp.input_text(("xpath", "//*/*[@name='groupName']"), self.subject_name)
        # 添加负责人
        bp.click(("id", "leadUser"))
        for u in self.lead_user:
            inp = school_driver.find_element("id", "unSelecetListSearch")
            inp.clear()
            inp.send_keys(u)
            bp.is_visible(("xpath", "//*/span[text()='{0}']".format(u))).click()
            bp.click(("id", "btn4Right"))
        bp.click(("xpath", "//*[@id='selectDialog']/div/div[3]/button[1]"))
        # 添加成员
        bp.click(("id", "groupUser"))
        for u in self.group_user:
            inp = school_driver.find_element("id", "unSelecetListSearch")
            inp.clear()
            inp.send_keys(u)
            bp.is_visible(("xpath", "//*/span[text()='{0}']".format(u))).click()
            bp.click(("id", "btn4Right"))
        bp.click(("xpath", "//*[@id='selectDialog']/div/div[3]/button[1]"))
        # 学科
        bp.click(("xpath", "//*[@id='subjectGroup']/div/div[4]/div[1]/div/div/div/input"))
        bp.sleep(1)
        bp.click(("xpath", "//*/dd[text()='{0}']".format(self.subject)))
        bp.click(("xpath", "//*/button[text()='确定']"))
        msg = bp.get_text_by_wait(("xpath", "//*/div[@type='dialog']/div"))
        if msg == "操作成功":
            print("学科组创建成功~~")
        else:
            print("学科组创建失败，{0}".format(msg))
        # 耗材管理
        bp.click(("xpath", "//*/li[@data-id='150666']"))
        bp.sleep(2)
        iframe1 = school_driver.find_element("xpath", "//*/iframe[@data-tab-id='150666']")
        school_driver.switch_to.frame(iframe1)
        bp.click(("xpath", "//*/a[@title='添加']"))
        bp.sleep(1)
        school_driver.switch_to.default_content()
        bp.click(("xpath", "//*[@id='materialWin']/div/div[1]/div[2]/div/div/div/input"))
        bp.sleep(1)
        bp.click(("xpath", "//*/dd[text()='{0}']".format(self.subject_name)))
        bp.input_text(("xpath", "//*/*[@name='totalPaperCount']"), self.paper_num)
        bp.click(("xpath", "//*/button[text()='确定']"))
        msg1 = bp.get_text_by_wait(("xpath", "//*/div[@type='dialog']/div"))
        if msg1 == "添加成功":
            print("该学科组耗材添加成功~~")
        else:
            print("耗材添加失败，{0}".format(msg1))
        # 全校文印-新建打印文件
        bp.click(("xpath", "//*/li[@data-id='150667']"))
        bp.sleep(2)
        iframe2 = school_driver.find_element("xpath", "//*/iframe[@data-tab-id='150667']")
        school_driver.switch_to.frame(iframe2)
        bp.click(("xpath", "//*/a[@title='添加']"))
        bp.sleep(1)
        school_driver.switch_to.default_content()
        bp.input_text(("xpath", "//*/*[@name='applyFileName']"), self.apply_file_name)
        bp.click(("xpath", "//*[@id='printWin']/div/div[1]/div[2]/div[2]/div/div/div/input"))
        bp.sleep(1)
        bp.click(("xpath", "//*/dd[text()='{0}']".format(self.subject_name)))
        bp.input_text(("xpath", "//*/*[@name='printCount']"), self.print_count)
        bp.input_text(("xpath", "//*/*[@name='paperCount']"), self.paper_count)
        bp.sleep(3)
        # 附件上传 (Robot 键盘操作)
        attach_path = os.path.join(PROJECT_ROOT, "..", "Files", "2017-2018学年下学期高二总评.xls")
        attach_path = os.path.abspath(attach_path)
        bp.click(("id", "addFile"))
        bp.is_visible(("class name", "webuploader-pick")).click()
        bp.sleep(1)
        self.robot_upload(attach_path)
        bp.is_visible(("xpath", "//*/button[text()='上传']")).click()
        bp.sleep(3)
        bp.click(("id", "btn-yes"))
        bp.click(("xpath", "//*/button[text()='确定']"))
        bp.sleep(1)
        msg2 = bp.get_text_by_wait(("xpath", "//*/div[@type='dialog']/div"))
        if msg2 == "操作成功":
            print("打印文件提交成功~~")
            bp.sleep(2)
            self.audit(school_driver, bp)
            bp.quit()
        else:
            print("文件提交失败，{0}".format(msg2))

    def robot_upload(self, file_path):
        """通过剪贴板 + 回车键在系统文件选择框中粘贴路径 (对应 Python Robot)"""
        import ctypes
        # 将路径写入剪贴板
        cmd = 'powershell -command "Set-Clipboard -Value \'{0}\'"'.format(file_path)
        subprocess.run(cmd, shell=True)
        time.sleep(1)
        # Ctrl+V 粘贴
        import pyautogui
        pyautogui.hotkey("ctrl", "v")
        time.sleep(1)
        pyautogui.press("enter")
        time.sleep(2)

    def audit(self, driver, bp):
        """审核"""
        iframe = driver.find_element("xpath", "//*/iframe[@data-tab-id='150667']")
        driver.switch_to.frame(iframe)
        x = driver.execute_script('return document.querySelectorAll(".default-tbody>tr").length;')
        for i in range(0, 1):
            driver.execute_script(
                'window.str=document.querySelectorAll(".default-tbody>tr");'
                'window.str1 = str[{0}].getElementsByTagName("td")[7].innerHTML;'.format(i))
            set_name = driver.execute_script("return window.str1;")
            if set_name == self.apply_file_name:
                driver.execute_script(
                    'var str2 = str[{0}].getElementsByTagName("td")[1];'
                    'window.str3 = str2.getElementsByTagName("label")[0];'.format(i))
                el = driver.execute_script("return window.str3;")
                el.click()
                bp.sleep(1)
        bp.click(("xpath", "//*/a[@title='审核通过']"))
        driver.switch_to.default_content()
        msg = bp.get_text_by_wait(("xpath", "//*/div[@type='dialog']/div"))
        if msg == "操作成功":
            print("{0}，审核通过~~".format(self.apply_file_name))
            bp.sleep(1)
            self.stamp(driver, bp)

    def stamp(self, driver, bp):
        """登录打印负责人进行打印"""
        driver.get(self.url + "/apps/desktop/index.html")
        user = driver.find_element("id", "userName")
        from selenium.webdriver.common.action_chains import ActionChains
        ActionChains(driver).move_to_element(user).perform()
        bp.is_visible(("id", "logout")).click()
        bp.sleep(1)
        driver.find_element("name", "userName").send_keys(self.stamp_id)
        driver.find_element("name", "userPwd").send_keys("123456")
        driver.find_element("id", "loginBtn").click()
        bp.sleep(2)
        driver.get(self.url + "/apps/print/index.html")
        bp.click(("xpath", "//*/li[@data-id='150667']"))
        bp.sleep(2)
        iframe = driver.find_element("xpath", "//*/iframe[@data-tab-id='150667']")
        driver.switch_to.frame(iframe)
        bp.sleep(1)
        x = driver.execute_script('return document.querySelectorAll(".default-tbody>tr").length;')
        for i in range(0, 1):
            driver.execute_script(
                'window.str=document.querySelectorAll(".default-tbody>tr");'
                'window.str1 = str[{0}].getElementsByTagName("td")[7].innerHTML;'.format(i))
            set_name = driver.execute_script("return window.str1;")
            if set_name == self.apply_file_name:
                driver.execute_script(
                    'var str2 = str[{0}].getElementsByTagName("td")[1];'
                    'window.str3 = str2.getElementsByTagName("label")[0];'.format(i))
                el = driver.execute_script("return window.str3;")
                el.click()
                bp.sleep(1)
        bp.click(("xpath", "//*/a[@title='打印']"))
        driver.switch_to.default_content()
        msg = bp.get_text_by_wait(("xpath", "//*/div[@type='dialog']/div"))
        if msg == "操作成功":
            print("{0}，打印通过~~".format(self.apply_file_name))
            print("程序执行完毕~~")
            bp.quit()