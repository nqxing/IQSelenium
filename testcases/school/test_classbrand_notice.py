# -*- coding: utf-8 -*-
"""
智慧校园-智屏系统-校园公告 测试
对应 Python: school/ClassbrandNotice.py
"""
import pytest

from config.config import SCHOOL_URL
from common.read_data import today
from pages.school.school_login_page import SchoolLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_classbrand_notice")


@pytest.mark.school
class TestClassbrandNotice:
    title = "标题名称" + today()

    def test_notice(self, school_driver):
        login = SchoolLoginPage(school_driver, SCHOOL_URL)
        bp = BasePage(school_driver)
        if not login.login("admin", "123456"):
            return
        school_driver.get(SCHOOL_URL + "/apps/classbrand/index.html")
        bp.sleep(2)
        # 内容管理
        menus4 = school_driver.find_elements("css selector", "li.menuItem")
        menus4[1].click()
        bp.sleep(1)
        menus5 = school_driver.find_elements("css selector", "#sidebarNav li")
        menus5[14].click()
        bp.sleep(1)
        menus5[15].click()
        bp.sleep(1)
        school_driver.switch_to.frame(1)
        bp.sleep(1)
        menus8 = school_driver.find_elements("css selector", ".tool-list a")
        menus8[1].click()
        bp.sleep(2)
        school_driver.switch_to.default_content()
        bp.input_text(("id", "title"), self.title)
        # 终端位置
        bp.click(("css selector", ".layui-select-title"))
        menus9 = school_driver.find_elements("css selector", "dl dd")
        menus9[1].click()
        bp.click(("css selector", ".layui-select-title"))
        bp.input_text(("id", "content"), "内容内容内容内容内容 ")
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='forms']/div[13]/div/button[1]"))
        school_driver.switch_to.frame(1)
        bp.sleep(1)
        message2 = bp.get_text_by_wait(("xpath", "//*/div[@type='dialog']/div"))
        if message2 == "操作成功":
            print("提交成功~~")
            bp.sleep(2)
            # 删除
            bp.click(("xpath", "//*[@id='table']/div/div[2]/table/tbody/tr[1]/td[2]/button[4]"))
            bp.sleep(2)
            school_driver.switch_to.default_content()
            bp.click(("xpath", "//*[@id='layui-layer2']/div[3]/a[1]"))
            bp.sleep(1)
            message3 = bp.get_text_by_wait(("xpath", "//*/div[@type='dialog']/div"))
            if message3 == "操作成功":
                print("删除成功~~")
                print("活动评价，新增校园公告 成功！")
                bp.sleep(5)
                bp.quit()
            else:
                raise AssertionError("删除失败，" + message3)
        else:
            raise AssertionError("提交失败，" + message2)