# -*- coding: utf-8 -*-
"""
智慧校园-活动课程 测试
对应 Python: school/Activity.py
"""
import pytest

from config.config import SCHOOL_URL
from common.read_data import today, tomorrow, after_tomorrow
from pages.school.school_login_page import SchoolLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_activity")


@pytest.mark.school
class TestActivity:
    def test_activity(self, school_driver):
        login = SchoolLoginPage(school_driver, SCHOOL_URL)
        bp = BasePage(school_driver)
        if not login.login("admin", "123456"):
            return
        # 打开活动课程
        school_driver.get(SCHOOL_URL + "/apps/activity/index.html")
        bp.sleep(2)
        menus4 = school_driver.find_elements("css selector", "li.menuItem")
        menus4[1].click()
        bp.sleep(1)
        menus5 = school_driver.find_elements("css selector", "#sidebarNav li")
        menus5[8].click()
        menus5[9].click()
        bp.sleep(1)
        # 切 frame
        menus7 = school_driver.find_elements("css selector", "iframe")
        school_driver.switch_to.frame(menus7[1])
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='table']/div/div[3]/div[1]/a[2]"))
        bp.sleep(2)
        school_driver.switch_to.default_content()
        bp.input_text(("id", "name"), "名家大师进校园" + today())
        # 删除 readonly
        bp.remove_readonly_by_id("signUpStartDatetime")
        bp.input_text(("id", "signUpStartDatetime"), today())
        bp.remove_readonly_by_id("signUpAbortDatetime")
        bp.input_text(("id", "signUpAbortDatetime"), tomorrow())
        bp.sleep(2)
        bp.remove_readonly_by_id("startDatetime")
        bp.input_text(("id", "startDatetime"), tomorrow())
        bp.sleep(2)
        bp.remove_readonly_by_id("endDatetime")
        bp.input_text(("id", "endDatetime"), after_tomorrow())
        bp.sleep(2)
        bp.input_text(("id", "note"), " 备注")
        bp.sleep(2)
        # 选择年级
        menus1 = school_driver.find_elements("css selector", "div.layui-form-checkbox")
        menus1[2].click()
        bp.sleep(2)
        # 学生数量
        menus2 = school_driver.find_elements("css selector", "input[name='gradeNum']")
        for el in menus2:
            el.send_keys("30")
        # 立即发布
        menus3 = school_driver.find_elements("css selector", "div.layui-unselect.layui-form-radio")
        menus3[0].click()
        bp.sleep(2)
        # 保存提交
        bp.click(("xpath", "//*/button[@lay-filter='formSubmitPostActive']"))
        message = bp.get_text_by_wait(("xpath", "//*/div[@type='dialog']/div"))
        if message == "操作成功":
            print("智慧校园-活动课程测试通过~~")
            bp.sleep(1)
        else:
            raise AssertionError("智慧校园-活动课程测试失败," + message)
        bp.sleep(5)
        bp.quit()