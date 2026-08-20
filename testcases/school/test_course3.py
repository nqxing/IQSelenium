# -*- coding: utf-8 -*-
"""
智慧校园-选课排课-自动化新增学科课程, 新建平行志愿选课任务 测试
对应 Python: school/Course3.py
"""
import os
import pytest

from config.config import SCHOOL_URL_DEV, DATA_DIR
from common.read_data import today_string5, today_string6, today_string3
from pages.school.school_login_page import SchoolLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_course3")


@pytest.mark.school
@pytest.mark.slow
class TestCourse3:
    url = SCHOOL_URL_DEV
    subject = ["平行学科"]
    course = [["课程yi"]]
    max_subject_num = "1"
    priority_sub = "数学"
    weektime = "3"
    credit = "5"
    classbegin = "高一"
    classfinish = "高二"
    grade = "高一"
    classnum = "2"
    studentmax = "20"

    def test_parallel_course(self, school_driver):
        login = SchoolLoginPage(school_driver, self.url)
        bp = BasePage(school_driver)
        if not login.login("admin_user", "123456"):
            return
        school_driver.get(self.url + "/apps/course/index.html")
        bp.sleep(2)
        array = [""] * len(self.subject)
        for j in range(len(self.subject)):
            self.new_discipline_course(school_driver, bp, j, array)
        self.write_course_file(array)
        self.parallel_course_task(school_driver, bp, array)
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
            bp.sleep(1)
            driver.find_element("xpath", "//*/li[@data-id='50267']").click()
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
                driver.find_element("xpath", "//*/li[@data-id='50236']").click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/li[@data-id='50323']").click()
                bp.sleep(2)
                driver.switch_to.frame(2)
                driver.find_element("xpath", "//*/form[@id='form']/div[2]/div/div/div/input").click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/dd[text()='{0}']".format(self.grade)).click()
                bp.sleep(1)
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
                driver.find_element("xpath", "//*/div[@id='addPointTaskform']/form/div[1]/div/div[3]/span").click()
                driver.find_element("xpath", "//*/button[text()='立即提交']").click()
                bp.sleep(1)
                msg3 = driver.find_element("xpath", "//*/div[@type='dialog']").text
                if "设置执行成功" in msg3:
                    bp.sleep(1)
                    print("学科【{0}】，已设置为平行志愿选课！".format(subject_name))
                    driver.refresh()
                    array[j] = subject_name

    def write_course_file(self, array):
        f3 = os.path.join(DATA_DIR, "3.txt")
        with open(f3, "w", encoding="utf-8") as f:
            for i in range(int(self.max_subject_num)):
                content = "{0}{1}_{2}(1)班".format(self.grade, array[i], self.course[i][0])
                f.write(content + "\n")
        print("课程清单已写入 data/3.txt")

    def parallel_course_task(self, driver, bp, array):
        driver.find_element("xpath", "//*/li[@data-id='50236']").click()
        bp.sleep(1)
        driver.find_element("xpath", "//*/li[@data-id='50370']").click()
        driver.find_element("xpath", "//*/li[@data-id='50371']").click()
        bp.sleep(2)
        driver.switch_to.frame(1)
        for i in range(len(array)):
            driver.find_element("xpath", "//*/form[@id='selectSearch']/div[2]/div/div/div/input").click()
            bp.sleep(1)
            driver.find_element("xpath", "//*/form[@id='selectSearch']/div[2]/div/div/dl/dd[text()='{0}']".format(self.grade)).click()
            bp.sleep(1)
            driver.find_element("xpath", "//*/form[@id='selectSearch']/div[3]/div/div/div/input").click()
            bp.sleep(1)
            driver.find_element("xpath", "//*/form[@id='selectSearch']/div[3]/div/div/dl/dd[text()='{0}']".format(array[i])).click()
            driver.find_element("xpath", "//*/form[@id='selectSearch']/div[4]/button").click()
            bp.sleep(1)
            driver.find_element("xpath", "//*/div[@id='table']/div/div[2]/table/tbody/tr/td[1]/a").click()
            bp.sleep(1)
            driver.find_element("xpath", "//*/div[@id='taskWin']/form/div[1]/div/div/div/input").click()
            bp.sleep(1)
            driver.find_element("xpath", "//*/div[@id='taskWin']/form/div[1]/div/div/dl/dd[text()='{0}']".format(self.priority_sub)).click()
            bp.sleep(1)
            driver.find_element("xpath", "//*/button[text()='确定']").click()
            bp.sleep(1)
            msg_yx = driver.find_element("xpath", "//*/div[@id='table']/div/div[2]/table/tbody/tr/td[4]").text
            if msg_yx == self.priority_sub:
                print("选课优先级设置成功")
            else:
                print("选课优先级设置失败，( {0} )".format(msg_yx))
        driver.switch_to.default_content()
        driver.find_element("xpath", "//*/li[@data-id='50372']").click()
        bp.sleep(2)
        driver.switch_to.frame(2)
        driver.find_element("xpath", "//*/a[@title='新增选课任务']").click()
        driver.switch_to.default_content()
        bp.sleep(1)
        taskname = today_string5()
        driver.find_element("xpath", "//*/div[@id='taskName']/input").send_keys("平行任务-" + taskname)
        driver.find_element("xpath", "//*/input[@name='maxSubjectNum']").send_keys(self.max_subject_num)
        driver.find_element("xpath", "//*/button[text()='确定']").click()
        bp.sleep(1)
        msg4 = driver.find_element("xpath", "//*/div[@type='dialog']").text
        if "操作成功" in msg4:
            bp.sleep(1)
            print("平行志愿任务名【平行任务-{0}】，新增成功！".format(taskname))
            driver.switch_to.frame(2)
            driver.find_element("xpath", "//*/input[@name='teacherPerDsPoint']").send_keys("平行任务-" + taskname)
            driver.find_element("xpath", "//*/button[text()='查询']").click()
            bp.sleep(1)
            driver.find_element("xpath", "//*/button[@title='课程清单']").click()
            bp.sleep(1)
            driver.find_element("id", "createCourseBtn").click()
            bp.sleep(1)
            driver.find_element("id", "addCourseBtn").click()
            bp.sleep(1)
            for i in range(len(array)):
                driver.find_element("xpath", "//*/form[@id='addCourseSearch']/div[1]/div/div/div/input").click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/form[@id='addCourseSearch']/div[1]/div/div/dl/dd[text()='{0}']".format(self.grade)).click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/form[@id='addCourseSearch']/div[2]/div/div/div/input").click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/form[@id='addCourseSearch']/div[2]/div/div/dl/dd[text()='{0}']".format(array[i])).click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/form[@id='addCourseSearch']/div[4]/button").click()
                bp.sleep(1)
                driver.find_element("xpath", "//*/div[@id='addCourseListTable']/div/div[1]/table/thead/tr/th[2]/label/span").click()
                driver.find_element("xpath", "//*/a[@title='添加课程']").click()
                driver.switch_to.default_content()
                bp.sleep(1)
                msg5 = driver.find_element("xpath", "//*/div[@type='dialog']").text
                if "操作成功" in msg5:
                    print("课程已添加至任务中")
                    bp.sleep(1)
                    driver.switch_to.frame(2)
                    if i + 1 != len(array):
                        driver.find_element("id", "addCourseBtn").click()
                        bp.sleep(1)
            driver.find_element("xpath", "//*/div[@id='addElectiveListTable']/div/div[1]/table/thead/tr/th[2]/label/span").click()
            driver.find_element("xpath", "//*/a[@title='批量修改']").click()
            bp.sleep(1)
            driver.switch_to.default_content()
            bp.remove_readonly_by_id("selectBeginTimeStr")
            begin_time = today_string6()
            driver.find_element("id", "selectBeginTimeStr").send_keys(begin_time)
            driver.find_element("xpath", "//*/label[text()='选课开始时间:']").click()
            driver.find_element("id", "selectBeginTimeStr").click()
            bp.sleep(1)
            driver.find_element("xpath", "//*/span[text()='选择时间']").click()
            bp.sleep(1)
            driver.find_element("xpath", "//*/span[text()='确定']").click()
            bp.sleep(1)
            bp.remove_readonly_by_id("selectEndTimeStr")
            end_time = today_string3()
            driver.find_element("id", "selectEndTimeStr").send_keys(end_time)
            driver.find_element("xpath", "//*/label[text()='选课开始时间:']").click()
            driver.find_element("id", "selectEndTimeStr").click()
            bp.sleep(1)
            driver.find_element("xpath", "//*/span[text()='选择时间']").click()
            bp.sleep(1)
            driver.find_element("xpath", "//*/span[text()='确定']").click()
            bp.sleep(1)
            driver.find_element("xpath", "//*/button[text()='确定']").click()
            bp.sleep(1)
            msg6 = driver.find_element("xpath", "//*/div[@type='dialog']").text
            if "操作成功" in msg6:
                bp.sleep(1)
                print("平行志愿时间设置成功")
                driver.switch_to.frame(2)
                driver.find_element("xpath", "//*/div[@id='addElectiveListTable']/div/div[1]/table/thead/tr/th[2]/label/span").click()
                driver.find_element("xpath", "//*/a[@title='发布']").click()
                driver.switch_to.default_content()
                bp.sleep(1)
                msg7 = driver.find_element("xpath", "//*/div[@type='dialog']").text
                if "操作成功" in msg7:
                    print("平行志愿选课任务发布成功！")
                    print("选课时间为：{0} - {1}".format(begin_time, end_time))
                    driver.quit()