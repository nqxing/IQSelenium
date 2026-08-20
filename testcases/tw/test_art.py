# -*- coding: utf-8 -*-
"""
天蛙综评-艺术测评 测试
对应 Python: ArtTest.py
"""
import os
import pytest

from config.config import TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD, PROJECT_ROOT
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_art")


@pytest.mark.tw
class TestArt:
    def test_art_evaluation(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        # 老师登录
        login.login_pc(TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD)
        # 打开工作台
        tw_driver.get(TW_PC_URL + "#/teacher/desk")
        bp.sleep(2)
        # 打开艺术测评权限分配
        tw_driver.get(TW_PC_URL + "#/teacher/appMg/authManage?moduleId=1&moduleName=%E8%89%BA%E6%9C%AF%E6%B5%8B%E8%AF%84")
        bp.sleep(2)
        # 增加人员
        bp.click(("css selector",
                            "#layout-content-main > div > div > div.el-tabs__content > div:nth-child(1) > div > div > div:nth-child(1) > div.ivu-card-body > div > div > div.users.h84 > div.btnGroup > img"))
        bp.sleep(2)
        # 选择人员
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[1]/div/div/div[1]/div[2]/div/div/div[2]/div/div/div/div[2]/div/div[1]/div/div[1]/div[3]/div/div/div[2]/div/ul[1]/li[1]/label/span/input"))
        bp.sleep(2)
        # 保存
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[1]/div/div/div[1]/div[2]/div/div/div[2]/div/div/div/div[2]/div/div[2]/button[1]"))
        bp.sleep(2)
        # 删除人员
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[1]/div/div/div[1]/div[2]/div/div/div[1]/div[3]/ul/li[1]/div/i"))
        bp.sleep(2)
        # 点击教学指标
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div/div[1]/div/div/div/div[3]"))
        bp.sleep(2)
        # 教学指标操作
        from selenium.webdriver.common.action_chains import ActionChains
        action = ActionChains(tw_driver)
        a1 = tw_driver.find_element("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[2]/div/div/div/div[2]/div[1]/div/div[1]/div[1]/div[2]/div[1]/ul/li[1]")
        action.move_to_element(a1).perform()
        bp.sleep(2)
        a2 = tw_driver.find_element("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[2]/div/div/div/div[2]/div[1]/div/div[1]/div[1]/div[2]/div[2]/div/div[1]/ul/li[1]")
        action.move_to_element(a2).click()
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[2]/div/div/div/div[2]/div[1]/div/div[1]/div[1]/div[2]/div[1]/ul/li[3]"))
        bp.sleep(2)
        # 编辑
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[2]/div/div/div/div[2]/div[1]/div/div[1]/div[2]/div[2]/div[2]/div/ul/li[1]/div/div[2]/div[3]/div[1]"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div/div[2]/div[2]/div/div/div/div[2]/div[1]/div/div[2]/div/div/div/div[2]/div/form/div[5]/button[1]"))
        bp.sleep(2)
        # 打开评价活动
        tw_driver.get(TW_PC_URL + "#/teacher/desk")
        bp.sleep(2)
        tw_driver.get(TW_PC_URL + "#/app/art/evaluateTask?moduleId=1&moduleName=%E8%89%BA%E6%9C%AF%E6%B5%8B%E8%AF%84")
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[1]/div[1]/div/div/div/div[3]"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/ul[2]/li[5]/button"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[4]/div[2]/div[1]/button"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[5]/div/div/div/div[2]/div/div[1]/div/div[1]/div[2]/div[1]/div/div[1]/div"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[5]/div/div/div/div[2]/div/div[1]/div/div[1]/div[2]/div[1]/div/div[2]/ul[2]/li"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[5]/div/div/div/div[2]/div/div[1]/div/div[1]/div[3]/div/div/div[2]/div/ul[1]/li[1]/label/span/input"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[5]/div/div/div/div[2]/div/div[2]/button[1]"))
        bp.sleep(1)
        bp.input_text(("xpath", "//*[@id='layout-content-main']/div/div[4]/div[2]/div[2]/div[3]/ul[1]/li[2]/textarea"), "这个学生很有艺术才华！")
        # 上传图片
        img_path = os.path.join(PROJECT_ROOT, "..", "images", "ly.png")
        tw_driver.find_element("xpath", "//*[@id='layout-content-main']/div/div[4]/div[2]/div[2]/div[3]/ul[2]/li[2]/div/div/div/input").send_keys(os.path.abspath(img_path))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[3]/div[1]/div/div[2]/button"))
        bp.sleep(2)
        log.info("天蛙综评，艺术测评，测试通过！")
        bp.sleep(5)
        bp.quit()