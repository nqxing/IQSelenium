# -*- coding: utf-8 -*-
"""
智慧校园-邮箱-邮件发送 测试
对应 Python: school/Email.py
"""
import pytest

from config.config import SCHOOL_URL
from pages.school.school_login_page import SchoolLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_email")


@pytest.mark.school
class TestEmail:
    def test_send_email(self, school_driver):
        login = SchoolLoginPage(school_driver, SCHOOL_URL)
        bp = BasePage(school_driver)
        if not login.login("admin", "123456"):
            return
        school_driver.get(SCHOOL_URL + "/apps/email/index.html")
        bp.sleep(2)
        # 写邮件
        bp.click(("id", "goWrite"))
        bp.sleep(2)
        iframe = school_driver.find_element("xpath", "//*/iframe[@allowtransparency='true']")
        school_driver.switch_to.frame(iframe)
        # 收件人 (JS 写入)
        bp.execute_js('var setName=document.getElementById("receiver");setName.innerHTML=\'<div class="email_text_input_item"><span data-id="11111111111111111111111111111111">蔡老师</span><a class="input_item_delete" href="#">×</a></div>\';')
        bp.sleep(1)
        # 抄送人
        bp.execute_js('var setName=document.getElementById("copyer");setName.innerHTML=\'<div class="email_text_input_item"><span data-id="1">管理员</span><a class="input_item_delete" href="#">×</a></div>\';')
        bp.sleep(1)
        # 标题
        bp.input_text(("id", "emailTitle"), "管理员发给蔡老师的邮件")
        bp.sleep(1)
        # 正文
        bp.execute_js('var setName=document.querySelector("#txtDiv>div");setName.innerHTML=\'<h1 style="text-align: center;"><b>管理员发的邮件</b></h1><div><b><br></b></div><h3 style="text-align: center;">快来上课了</h3>\';')
        bp.sleep(1)
        bp.click(("xpath", "//*/button[text()='发送']"))
        try:
            msg = school_driver.find_element("xpath", "//*/div[text()='发送成功']").text
            if msg == "发送成功":
                print("邮件发送成功！")
                bp.sleep(3)
        except Exception:
            raise AssertionError("邮件发送失败")
        log.info("智慧校园-邮箱-邮件发送，自动化测试， 测试通过！")
        bp.sleep(3)
        bp.quit()