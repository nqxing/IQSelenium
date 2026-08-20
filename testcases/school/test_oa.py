# -*- coding: utf-8 -*-
"""
智慧校园-OA协同办公-工作流配置 测试
对应 Python: school/Oa.py
"""
import pytest

from config.config import SCHOOL_URL
from common.read_data import today
from pages.school.school_login_page import SchoolLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_oa")


@pytest.mark.school
class TestOa:
    def test_workflow(self, school_driver):
        login = SchoolLoginPage(school_driver, SCHOOL_URL)
        bp = BasePage(school_driver)
        if not login.login("admin", "123456"):
            return
        flow_name = "工作流名称" + today()
        school_driver.get(SCHOOL_URL + "/apps/oa/index.html")
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='app']/header/ul/li[5]"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='sidebarNav']/li"))
        bp.sleep(2)
        school_driver.switch_to.frame(1)
        bp.sleep(1)
        menus6 = school_driver.find_elements("css selector", "a.btn-primary")
        menus6[0].click()
        bp.sleep(1)
        school_driver.switch_to.frame("frame")
        bp.input_text(("css selector", "input[name=wkname]"), flow_name)
        bp.input_text(("css selector", "textarea[name=wkdesc]"), "工作流描述")
        bp.sleep(1)
        bp.click(("css selector", "button[id=next]"))
        bp.sleep(5)
        menus7 = school_driver.find_elements("css selector", "button.md-ink-ripple")
        for idx in (0, 1, 2, 3, 4, 5):
            menus7[idx].click()
        input0 = school_driver.find_element("css selector", "input[id=input_0]")
        input0.clear()
        input0.send_keys(flow_name)
        bp.sleep(2)
        menus8 = school_driver.find_elements(
            "css selector", "button.md-button.md-raised.md-primary.md-button.md-ink-ripple")
        menus8[2].click()
        bp.sleep(2)
        print("OA协同办公,操作后续动作由人工完成!")
        log.info("智慧校园-OA协同办公-工作流配置 测试通过")