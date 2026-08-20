# -*- coding: utf-8 -*-
"""
天蛙综评-写实记录 测试
对应 Python: Record.py
"""
import os
import pytest

from config.config import TW_PC_URL, TW_USER_STUDENT, TW_PASSWORD, PROJECT_ROOT
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_record")


@pytest.mark.tw
class TestRecord:
    student = "student_weng"
    password = "123456"

    def test_record(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        # 学生 PC 登录
        login.login_pc_loggin_btn(TW_PC_URL, self.student, self.password)
        # 新增写实记录
        bp.click(("xpath", "//*[@id='layout-main']/div/div[6]/div[1]/div/button"))
        bp.sleep(2)
        bp.input_text(("xpath", "//*[@id='layout-main']/div/form/div[1]/div/div/textarea"), "  写实记录内容")
        # 标签
        bp.click(("xpath", "//*[@id='layout-main']/div/form/div[2]/div/div/div[1]"))
        bp.sleep(1)
        bp.click(("xpath", "//*[@id='layout-main']/div/form/div[2]/div/div/div[2]/ul[2]/li[1]"))
        bp.sleep(1)
        # 是否获奖
        bp.click(("xpath", "//*[@id='layout-main']/div/form/div[4]/div/span"))
        bp.sleep(2)
        # 主办单位
        bp.input_text(("xpath", "//*[@id='layout-main']/div/form/div[5]/div[2]/div/div/input"), "锐达互动科技有限公司")
        # 获奖类型
        bp.click(("xpath", "//*[@id='layout-main']/div/form/div[5]/div[1]/div/div/div[1]"))
        bp.click(("xpath", "//*[@id='layout-main']/div/form/div[5]/div[1]/div/div/div[2]/ul[2]/li[1]"))
        bp.sleep(2)
        # 获奖级别
        bp.click(("xpath", "//*[@id='layout-main']/div/form/div[5]/div[3]/div/div/div[1]"))
        bp.click(("xpath", "//*[@id='layout-main']/div/form/div[5]/div[3]/div/div/div[2]/ul[2]/li[1]"))
        bp.sleep(2)
        # 获奖项目 / 等第
        bp.input_text(("xpath", "//*[@id='layout-main']/div/form/div[5]/div[4]/div/div/input"), "锐达软件设计大赛")
        bp.input_text(("xpath", "//*[@id='layout-main']/div/form/div[5]/div[5]/div/div/input"), "三等奖")
        bp.sleep(2)
        # 上传获奖证书
        img = os.path.join(PROJECT_ROOT, "..", "images", "ly.png")
        tw_driver.find_elements("css selector", "input[type='file']")[1].send_keys(os.path.abspath(img))
        bp.sleep(2)
        # 发布
        bp.click(("xpath", "//*[@id='layout-main']/div/form/div[6]/div/button"))
        bp.sleep(1)
        # 点赞
        bp.click(("xpath", "//*[@id='recordMain']/div[1]/div[6]/div[2]/img"))
        bp.sleep(2)
        # 评论
        bp.input_text(("xpath", "//*[@id='recordMain']/div[1]/div[7]/input"), " 评论内容")
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='recordMain']/div[1]/div[7]/button"))
        bp.sleep(1)
        # 删除
        bp.click(("xpath", "//*[@id='recordMain']/div[1]/div[1]/div/div[1]/i"))
        bp.sleep(3)
        bp.click(("xpath", "//*[@id='recordMain']/div[1]/div[1]/div/div[1]/i"))
        bp.sleep(2)
        bp.click(("xpath", "//*[@id='recordMain']/div[1]/div[1]/div/div[2]/ul/li[2]"))
        bp.sleep(2)
        bp.click(("xpath", "/html/body/div[5]/div[2]/div/div/div/div/div[3]/button[2]"))
        bp.sleep(2)
        log.info("天蛙综评，写实记录  测试通过！")
        bp.sleep(5)
        bp.quit()