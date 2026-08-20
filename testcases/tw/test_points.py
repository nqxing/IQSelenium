# -*- coding: utf-8 -*-
"""
天蛙综评-积分中心-关联积分设置评价任务 测试
对应 Python: Points.py
"""
import pytest

from config.config import TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_points")


@pytest.mark.tw
class TestPoints:
    def test_points_task(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        login.login_pc(TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD)
        # 工作台
        tw_driver.get(TW_PC_URL + "#/teacher/desk")
        bp.sleep(2)
        # 操行评价
        tw_driver.get(TW_PC_URL + "#/app/index?moduleId=8&moduleName=操行评价")
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='app']/div/div[2]/div/ul/li[1]"))
        # 配置评价活动页面
        tw_driver.get(TW_PC_URL + "/#/app/quality/normInfo/28?moduleId=8&moduleName=%E6%93%8D%E8%A1%8C%E8%AF%84%E4%BB%B7")
        bp.sleep(2)
        # 添加评价活动
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[1]/div[2]/div[2]/div[1]/div[2]/button/span"))
        import time as _time
        name = "自动化测试评价活动（启用积分）" + str(int(_time.time() * 1000))
        bp.input_text(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[1]/div[1]/div/div/input"), name)
        bp.input_text(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[1]/div[2]/div/div/textarea"), "自动化测试评价活动（启用积分）")
        # 评价类型 覆盖评价
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[1]/div[3]/div/div/div[1]/div/span"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[1]/div[3]/div/div/div[2]/ul[2]/li[2]"))
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[1]/div[4]/button/span"))
        bp.sleep(2)
        # 选择评价人-班主任
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[2]/div[1]/div/div/label[3]"))
        # 评价方式 星级评价
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[2]/div[5]/div/div/div[1]/div/span"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[2]/div[5]/div/div/div[2]/ul[2]/li[1]"))
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[2]/div[7]/button[2]/span"))
        bp.sleep(2)
        # 评价周期-每日
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[3]/div[2]/div/div/div[1]/div/span"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[3]/div[2]/div/div/div[2]/ul[2]/li[1]"))
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[3]/div[1]/div/div/div[2]"))
        # 启用积分 (JS click)
        tw_driver.execute_script("arguments[0].click();", tw_driver.find_element(
            "xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[3]/div[4]/div/span/span"))
        bp.sleep(2)
        # 积分关联配置
        bp.input_text(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[3]/div[5]/div/div[1]/div[2]/div[2]/input"), "10")
        bp.input_text(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[3]/div[5]/div/div[2]/div[2]/div[2]/input"), "8")
        bp.input_text(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[3]/div[5]/div/div[3]/div[2]/div[2]/input"), "6")
        bp.input_text(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[3]/div[5]/div/div[4]/div[2]/div[2]/input"), "4")
        bp.input_text(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[3]/div[5]/div/div[5]/div[2]/div[2]/input"), "2")
        # 完成
        bp.click(("xpath", "//*[@id='layout-content-main']/div/div[2]/div/div/div/div[2]/div/form[3]/div[6]/button[2]/span"))
        bp.sleep(2)
        try:
            msg = tw_driver.find_element("xpath", "//*/div[text()='操作成功']").text
            if msg == "操作成功":
                print("评价活动关联积分设置完成！")
            bp.sleep(3)
        except Exception:
            print("操作失败！评价活动关联积分设置失败！")
        bp.quit()