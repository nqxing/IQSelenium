# -*- coding: utf-8 -*-
"""
天蛙综评-教师发布行政公告 测试
对应 Python: TeaAnnouncement.py
"""
import pytest

from config.config import TW_PC_URL, TW_APP_URL, TW_PASSWORD
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_tea_announcement")


@pytest.mark.tw
class TestTeaAnnouncement:
    user = "teacher_lin"
    title = "公告标题20250101"

    def test_publish_announcement(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        login.login_pc_loggin_btn(TW_PC_URL, self.user, TW_PASSWORD)
        # 公告管理菜单
        menus1 = tw_driver.find_elements("css selector", ".ivu-menu-submenu-title")
        menus1[0].click()
        bp.sleep(2)
        menus2 = tw_driver.find_elements("css selector", ".ivu-menu-item")
        menus2[0].click()
        bp.sleep(2)
        # 发布公告
        bp.click(("css selector", "button.ivu-btn.ivu-btn-primary"))
        bp.sleep(2)
        tw_driver.switch_to.frame(0)
        tw_driver.find_element("css selector", "body").send_keys("公告详情，公告详情，公告详情，公告详情，公告详情，公告详情，公告详情，公告详情，公告详情， ")
        tw_driver.switch_to.default_content()
        bp.click(("xpath", "//*/input[@class='ivu-checkbox-input']"))
        bp.input_text(("xpath", "//*/input[@placeholder='请输入发布机构']"), "锐达学校")
        bp.input_text(("xpath", "//*/input[@placeholder='请输入标题']"), self.title)
        bp.sleep(2)
        bp.click(("css selector", "button.ivu-btn.ivu-btn-primary"))
        bp.sleep(2)
        # 首页查看
        bp.click(("xpath", "//*[@id='app']/div/div[1]/div/div[2]/ul/li[1]"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[1]/div[1]/div[2]/div/ul/li[1]"))
        bp.sleep(2)
        # APP查看公告
        tw_driver.set_window_size(400, 650)
        tw_driver.get(TW_APP_URL + "/mobile/stuCourse/index.html")
        bp.sleep(2)
        login.input_text(("css selector", "#account"), self.user)
        login.input_text(("css selector", "#pwd"), TW_PASSWORD)
        bp.sleep(1)
        bp.click(("css selector", "#login"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='teacher_home']/div[1]/a"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='rows']/a[1]"))
        bp.sleep(2)
        bp.click(("xpath", "/html/body/header/a"))
        bp.sleep(1)
        bp.click(("xpath", "/html/body/header/a"))
        # 删除公告
        tw_driver.maximize_window()
        tw_driver.get(TW_PC_URL + "/#/teacher/teaAnnouncement/admin")
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div[2]/table/tbody/tr[1]/td[4]/div/div/button[2]"))
        bp.sleep(1)
        bp.click(("xpath", "/html/body/div[4]/div[2]/div/div/div/div/div[2]/button[2]"))
        bp.sleep(1)
        log.info("天蛙综评，公告发布及查看测试通过！")
        bp.sleep(5)
        bp.quit()