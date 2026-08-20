# -*- coding: utf-8 -*-
"""
天蛙综评-评条 测试
对应 Python: Criticism.py
"""
import pytest

from config.config import (TW_PC_URL, TW_APP_URL, TW_USER_TEACHER, TW_PASSWORD,
                           TW_USER_STUDENT, TW_USER_PARENT)
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_criticism")


@pytest.mark.tw
class TestCriticism:
    teacher = "teacher_zhang"
    student = "S350783200113000006"

    def test_criticism(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        # ===== 老师登录 =====
        login.login_pc_loggin_btn(TW_PC_URL, self.teacher, TW_PASSWORD)
        # 点工作台
        tw_driver.get(TW_PC_URL + "/#/app/index?moduleId=3&moduleName=%E8%AF%84%E6%9D%A1")
        bp.sleep(2)
        # 点击登记菜单
        bp.click(("xpath", "//*[@id='app']/div/div[2]/div/ul/li[1]"))
        bp.sleep(1)
        # 违纪登记
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div/div[1]/div[2]/button/span"))
        bp.sleep(1)
        # 增加学生
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[3]/div[2]/div[1]/button"))
        bp.sleep(1)
        # 选择年级
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[5]/div/div/div/div[2]/div/div[1]/div/div[1]/div[2]/div[1]/div/div[1]/div/span"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[5]/div/div/div/div[2]/div/div[1]/div/div[1]/div[2]/div[1]/div/div[2]/ul[2]/li[1]"))
        bp.sleep(1)
        # 选择学生
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[5]/div/div/div/div[2]/div/div[1]/div/div[1]/div[3]/div/div/div[2]/div/ul[1]/li[1]/label/span/input"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[5]/div/div/div/div[2]/div/div[2]/button[1]"))
        bp.sleep(1)
        # 点击绿条
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[3]/div[2]/div[2]/div[2]/div[1]/ul/li[1]"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[3]/div[2]/div[2]/div[2]/div[2]/ul/li[1]"))
        bp.sleep(1)
        # 保存
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[4]/button"))
        bp.sleep(2)

        # ===== 学生登录查看 =====
        login.login_pc_loggin_btn(TW_PC_URL, self.student, TW_PASSWORD)
        tw_driver.get(TW_PC_URL + "/#/app/index?moduleId=3&moduleName=%E8%AF%84%E6%9D%A1")
        bp.sleep(1)
        # 切换到最新窗口
        windows = tw_driver.window_handles
        tw_driver.switch_to.window(windows[-1])
        bp.sleep(2)
        # 报表统计
        bp.click(("xpath", "//*[@id='app']/div/div[2]/div/ul/li"))
        bp.sleep(2)

        # ===== 手机APP登录查看 =====
        tw_driver.set_window_size(400, 650)
        tw_driver.get(TW_APP_URL + "/mobile/stuCourse/index.html")
        bp.sleep(2)
        login.input_text(("css selector", "#account"), self.teacher)
        login.input_text(("css selector", "#pwd"), TW_PASSWORD)
        bp.sleep(1)
        bp.click(("css selector", "#login"))
        bp.sleep(1)
        # 滚动到底部
        tw_driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='teacher_home']/div[12]"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='leftData']/div[1]"))
        bp.sleep(2)
        bp.click(("xpath", "/html/body/header/a"))
        bp.sleep(1)
        bp.click(("xpath", "/html/body/header/a"))
        log.info("天蛙综评，评条 测试通过！")
        bp.sleep(5)
        bp.quit()