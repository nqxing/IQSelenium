# -*- coding: utf-8 -*-
"""
智慧校园-选课排课-自动化新增学科课程, 新建时间优先选课任务 测试
对应 Python: school/Course1.py
"""
import os
import pytest

from config.config import SCHOOL_URL_DEV, DATA_DIR, PROJECT_ROOT
from common.read_data import today_string5, today_string6, today_string3
from pages.school.school_login_page import SchoolLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_course1")


@pytest.mark.school
@pytest.mark.slow
class TestCourse1:
    url = SCHOOL_URL_DEV
    subject = ["时间学科", "时间学科"]
    course = [["课程yi", "课程er"], ["课程san", "课程si"]]
    max_subject_num = "3"
    weektime = "3"
    credit = "5"
    classbegin = "高一"
    classfinish = "高二"
    grade = "高一"
    classnum = "1"
    studentmax = "20"

    def test_time_course(self, school_driver):
        login = SchoolLoginPage(school_driver, self.url)
        bp = BasePage(school_driver)
        if not login.login("school_admin", "Demo@2024"):
            return
        # 打开选课排课
        school_driver.get(self.url + "/apps/course/index.html")
        bp.sleep(2)
        array = [""] * len(self.subject)
        for j in range(len(self.subject)):
            self.new_discipline_course(school_driver, bp, j, array)
        # 写入 Files/1.txt
        self.write_course_file(array)
        self.time_course_task(school_driver, bp, array)
        bp.quit()

    def new_discipline_course(self, driver, bp, j, array):
        menus4 = driver.find_elements("css selector", "li.child-module")
        menus4[0].click()
        bp.sleep(2)
        driver.switch_to.frame(1)
        driver.find_element("xpath", "//*/a[@buttontype='add']").click()
        bp.sleep(1)
        driver.switch_to.default_content()
        sub_time = today_string5()
        subject_name = "{0}-{1}".format(self.subject[j], sub_time)
        driver.find_element("xpath", "//*/input[@placeholder='请输入学科名']").send_keys(subject_name)
        driver.find_element("xpath", "//*/input[@placeholder='请输入编号']").send_keys("A" + sub_time + str(j))
        driver.find_element("xpath", "//*/div[@class='layui-input-block']/button[1]").click()
        bp.sleep(1)
        msg = driver.find_element("xpath", "//*/div[@type='dialog']").text
        if "操作成功" in msg:
            bp.sleep(1)
            print("学科【{0}】，新增成功！".format(subject_name))
            driver.refresh()
            bp.sleep(2)
            driver.find_element("xpath", "//*[@id='sidebarNav']/li/ol/li[2]/a").click()
            bp.sleep(2)
            driver.switch_to.frame(1)
            driver.find_element("xpath", "//*/div[@title='{0}']".format(subject_name)).click()
            bp.sleep(1)
            for i in range(len(self.course[j])):
                driver.find_element("xpath", "//*/a[@title='添加']").click()
                bp.sleep(1)
                driver.switch_to.default_content()
                driver.find_element("xpath", "//*/input[@placeholder='请输入课程名称']").send_keys(subject_name + "_" + self.course[j][i])
                driver.find_element("xpath", "//*/input[@placeholder='请输入课程编号']").send_keys("B" + sub_time + str(j) + str(i))
                driver.find_element("xpath", "//*/input[@placeholder='请输入周学时']").send_keys(self.weektime)
                driver.find_element("xpath", "//*/input[@placeholder='请输入学分分值']").send_keys(self.credit)
                driver.find_element("xpath", "//*/form[@id='formId']/div[4]/div[1]/div/div/div/input[@placeholder='请选择']").click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/dd[text()='{0}']".format(self.classbegin)).click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/form[@id='formId']/div[4]/div[2]/div/div/div/input[@placeholder='请选择']").click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/form[@id='formId']/div[4]/div[2]/div/div/dl/dd[text()='{0}']".format(self.classfinish)).click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/div[@class='layui-input-block']/button[1]").click()
                bp.sleep(1)
                msg1 = driver.find_element("xpath", "//*/div[@type='dialog']").text
                if "操作成功" in msg1:
                    bp.sleep(1)
                    print("学科【{0}】，课程【{1}】，新增成功！".format(subject_name, self.course[j][i]))
                    driver.switch_to.frame(1)
                    bp.sleep(1)
            # 全选课程 添加到年级课程池
            driver.find_element("id", "checkAllSpan").click()
            driver.find_element("xpath", "//*/div[@class='tool-list']/a[3]").click()
            bp.sleep(2)
            driver.switch_to.default_content()
            driver.find_element("xpath", "//*/form[@id='gradeCourseInfo']/div[1]/div[2]/div/div/div/input").click()
            bp.sleep(1)
            driver.find_element("xpath", "//*/dd[text()='{0}']".format(self.grade)).click()
            bp.sleep(1)
            driver.find_element("xpath", "//*/input[@placeholder='请输入班级数量']").send_keys(self.classnum)
            driver.find_element("xpath", "//*/input[@placeholder='请输入学生上限']").send_keys(self.studentmax)
            driver.find_element("xpath", "//*/div[@class='layui-input-block']/button[1]").click()
            bp.sleep(1)
            msg2 = driver.find_element("xpath", "//*/div[@type='dialog']").text
            if "操作成功" in msg2:
                print("学科【{0}】下课程已添加至【{1}】课程池！".format(subject_name, self.grade))
                bp.sleep(1)
                driver.find_element("xpath", "//*/li[@data-name='选课管理']").click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/li[@data-name='设置选课模式']").click()
                bp.sleep(2)
                driver.switch_to.frame(2)
                driver.find_element("xpath", "//*/form[@id='form']/div[2]/div/div/div/input").click()
                bp.sleep(2)
                driver.find_element("xpath", "//*/dd[text()='{0}']".format(self.grade)).click()
                bp.sleep(2)
                driver.find_element("xpath", "//*/form[@id='form']/div[3]/div/div/div/input").click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/form[@id='form']/div[3]/div/div/dl/dd[text()='{0}']".format(subject_name)).click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/button[text()='查询']").click()
                bp.sleep(1)
                driver.find_element("id", "checkAllSpan").click()
                driver.find_element("xpath", "//*/a[@title='设置选课模式']").click()
                bp.sleep(1)
                driver.switch_to.default_content()
                driver.find_element("xpath", "//*/div[@id='addPointTaskform']/form/div[1]/div/div[1]/span").click()
                driver.find_element("xpath", "//*/button[text()='立即提交']").click()
                bp.sleep(1)
                msg3 = driver.find_element("xpath", "//*/div[@type='dialog']").text
                if "设置执行成功" in msg3:
                    bp.sleep(1)
                    print("学科【{0}】，已设置为时间优先选课！".format(subject_name))
                    driver.refresh()
                    array[j] = subject_name
        else:
            print("学科新增失败，( {0} )".format(msg))

    def write_course_file(self, array):
        f1 = os.path.join(DATA_DIR, "1.txt")
        with open(f1, "w", encoding="utf-8") as f:
            for i in range(int(self.max_subject_num)):
                content = "{0}{1}_{2}(1)班".format(self.grade, array[i], self.course[i][0])
                f.write(content + "\n")
        print("课程清单已写入 Files/1.txt")

    def time_course_task(self, driver, bp, array):
        driver.find_element("xpath", "//*/li[@data-name='选课管理']").click()
        bp.sleep(1)
        driver.find_element("xpath", "//*/li[@data-name='时间优先选课']").click()
        driver.find_element("xpath", "//*/li[@data-name='选课任务管理']").click()
        bp.sleep(2)
        driver.switch_to.frame(1)
        driver.find_element("xpath", "//*/a[@title='新增选课任务']").click()
        driver.switch_to.default_content()
        bp.sleep(1)
        taskname = today_string5()
        driver.find_element("xpath", "//*/input[@id='name']").send_keys("时间任务-" + taskname)
        driver.find_element("xpath", "//*/input[@id='maxSubjectNum']").send_keys(self.max_subject_num)
        driver.find_element("xpath", "//*/button[text()='确定']").click()
        bp.sleep(1)
        msg4 = driver.find_element("xpath", "//*/div[@type='dialog']").text
        if "新增选课任务成功" in msg4:
            bp.sleep(1)
            print("时间优先任务名【时间任务-{0}】，新增成功！".format(taskname))
            driver.switch_to.frame(1)
            driver.find_element("xpath", "//*/input[@name='teacherPerDsPoint']").send_keys("时间任务-" + taskname)
            driver.find_element("xpath", "//*/button[text()='查询']").click()
            bp.sleep(1)
            driver.find_element("xpath", "//*/button[@title='课程清单']").click()
            bp.sleep(1)
            for i in range(len(array)):
                driver.find_element("xpath", "//*/a[@title='添加课程']").click()
                bp.sleep(2)
                driver.switch_to.default_content()
                iframe = driver.find_element("xpath", "//*/iframe[@allowtransparency='true']")
                driver.switch_to.frame(iframe)
                driver.find_element("xpath", "//*/form[@id='forms']/div[2]/div/div/div/input").click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/form[@id='forms']/div[2]/div/div/dl/dd[text()='{0}']".format(self.grade)).click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/form[@id='forms']/div[3]/div/div/div/input").click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/form[@id='forms']/div[3]/div/div/dl/dd[text()='{0}']".format(array[i])).click()
                driver.find_element("xpath", "//*/button[text()='查询']").click()
                bp.sleep(1)
                driver.find_element("id", "checkAllSpan").click()
                driver.find_element("xpath", "//*/a[@title='添加课程']").click()
                bp.sleep(1)
                driver.switch_to.default_content()
                driver.find_element("xpath", "//*/a[text()='确定']").click()
                bp.sleep(1)
                msg5 = driver.find_element("xpath", "//*/div[@type='dialog']").text
                if "操作成功" in msg5:
                    print("课程已添加至任务中")
                    bp.sleep(1)
                    driver.switch_to.frame(1)
            # 全选发布
            driver.find_element("xpath", "//*/div[@id='table']/div/div[1]/table/thead/tr/th[2]/label/span").click()
            driver.find_element("xpath", "//*/a[@title='发布课程']").click()
            bp.sleep(2)
            driver.switch_to.default_content()
            iframe1 = driver.find_element("xpath", "//*/iframe[@allowtransparency='true']")
            driver.switch_to.frame(iframe1)
            bp.remove_readonly_by_id("beginTime")
            begin_time = today_string6()
            driver.find_element("id", "beginTime").send_keys(begin_time)
            driver.find_element("xpath", "//*/label[text()='选课开始日期:']").click()
            bp.remove_readonly_by_id("endTime")
            end_time = today_string3()
            driver.find_element("id", "endTime").send_keys(end_time)
            driver.find_element("xpath", "//*/label[text()='选课开始日期:']").click()
            driver.find_element("xpath", "//*/button[text()='确定']").click()
            bp.sleep(1)
            msg6 = driver.find_element("xpath", "//*/div[@type='dialog']").text
            if "操作成功" in msg6:
                bp.sleep(1)
                print("时间优先选课任务发布成功！")
                print("选课时间为：{0} - {1}".format(begin_time, end_time))
                driver.quit()