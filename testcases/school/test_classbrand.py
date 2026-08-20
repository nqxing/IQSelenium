# -*- coding: utf-8 -*-
"""
智慧校园-智屏系统-终端信息 测试
对应 Python: school/Classbrand.py
"""
import pytest

from config.config import SCHOOL_URL
from pages.school.school_login_page import SchoolLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_classbrand")


@pytest.mark.school
class TestClassbrand:
    def test_terminal(self, school_driver):
        login = SchoolLoginPage(school_driver, SCHOOL_URL)
        bp = BasePage(school_driver)
        if not login.login("admin", "123456"):
            return
        school_driver.get(SCHOOL_URL + "/apps/classbrand/index.html")
        bp.sleep(2)
        # 终端信息
        menus5 = school_driver.find_elements("css selector", "#sidebarNav li")
        menus5[0].click()
        school_driver.switch_to.frame(1)
        bp.sleep(1)
        menus6 = school_driver.find_elements("css selector", ".tool-list a")
        menus6[1].click()
        bp.sleep(1)
        school_driver.switch_to.default_content()
        bp.input_text(("css selector", "input[name=name]"), "终端名称")
        bp.input_text(("css selector", "input[name=communicationNumber]"), "终端编号")
        # 终端管理员
        bp.execute_js("var setName=document.getElementsByName('managerName')[0];setName.removeAttribute('readonly');")
        bp.input_text(("css selector", "input[name=managerName]"), "蔡老师")
        bp.execute_js("var setName=document.getElementById('managerId');setName.value='11111111111111111111111111111111';")
        # 终端位置
        bp.click(("css selector", ".layui-select-title"))
        menus8 = school_driver.find_elements("css selector", "dl dd")
        menus8[4].click()
        bp.input_text(("css selector", "textarea[name=note]"), "备注信息")
        bp.sleep(2)
        menus7 = school_driver.find_elements("css selector", "button.layui-btn")
        menus7[0].click()
        bp.sleep(4)
        school_driver.switch_to.frame(1)
        menus9 = school_driver.find_elements("css selector", "button.a-btn-o")
        menus9[-1].click()
        bp.sleep(1)
        school_driver.switch_to.default_content()
        bp.sleep(1)
        bp.click(("css selector", "a.layui-layer-btn0"))
        bp.sleep(1)
        message = school_driver.find_element("xpath", "//*/div[@type='dialog']/div").text
        if message == "删除成功":
            print("智屏系统-终端信息  删除成功！")
            bp.sleep(5)
            bp.quit()
        else:
            raise AssertionError("智屏系统-终端信息  删除失败," + message)