# -*- coding: utf-8 -*-
"""
智慧校园-评教-自动化发布评教活动 测试
对应 Python: school/Elat.py
"""
import pytest

from config.config import SCHOOL_URL
from common.read_data import today, today_string3
from pages.school.school_login_page import SchoolLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_elat")


@pytest.mark.school
class TestElat:
    evaluate_name = "评教活动名称" + today()
    type_name = "指标评星打分"
    grade = ["一年级", "二年级"]
    begin_time = today()
    end_time = today_string3()

    def test_publish_elat(self, school_driver):
        login = SchoolLoginPage(school_driver, SCHOOL_URL)
        bp = BasePage(school_driver)
        if not login.login("admin", "123456"):
            return
        # 打开评教
        school_driver.get(SCHOOL_URL + "/apps/elat/index.html?enter=shortcut&menu=50411&module=50412")
        bp.sleep(2)
        bp.click(("xpath", "//*/li[@data-id='50436']"))
        bp.sleep(2)
        school_driver.switch_to.frame(1)
        bp.sleep(2)
        bp.click(("xpath", "//*/a[@title='发起评教']"))
        bp.sleep(2)
        school_driver.switch_to.default_content()
        bp.sleep(1)
        iframe = school_driver.find_element("xpath", "//*/iframe[@allowtransparency='true']")
        school_driver.switch_to.frame(iframe)
        bp.sleep(1)
        # 活动名称
        bp.input_text(("id", "evaluateName"), self.evaluate_name)
        bp.sleep(1)
        # 开始时间
        bp.remove_readonly_by_id("starTime")
        bp.input_text(("id", "starTime"), self.begin_time)
        bp.sleep(1)
        bp.click(("xpath", "//*/label[text()='开始时间:']"))
        # 结束时间
        bp.remove_readonly_by_id("endTime")
        bp.input_text(("id", "endTime"), self.end_time)
        bp.sleep(1)
        bp.click(("xpath", "//*/label[text()='开始时间:']"))
        bp.sleep(1)
        # 评价类型
        bp.click(("xpath", "//*/form[@id='form']/div[3]/div/div/div/div/input"))
        bp.sleep(1)
        bp.click(("xpath", "//*/dd[text()='{0}']".format(self.type_name)))
        bp.sleep(1)
        # 选择年级
        for g in self.grade:
            bp.click(("xpath", "//*/span[text()='{0}']".format(g)))
            bp.sleep(1)
        # 学科、课程
        bp.click(("xpath", "//*/form[@id='form']/div[5]/div/div[2]/div/span"))
        bp.sleep(1)
        bp.click(("xpath", "//*/form[@id='form']/div[6]/div/div[2]/div/span"))
        bp.sleep(1)
        # 确定发布
        bp.click(("xpath", "//*/button[text()='确定']"))
        bp.sleep(1)
        message3 = bp.get_text_by_wait(("xpath", "//*/div[@type='dialog']/div"))
        if message3 == "操作成功":
            print("评教发起成功~~")
            school_driver.switch_to.default_content()
            school_driver.switch_to.frame(1)
            bp.sleep(2)
            td = school_driver.find_element("xpath", "//*/td[text()='{0}']/../td[2]/button[3]".format(self.end_time))
            td.click()
            bp.sleep(2)
            school_driver.switch_to.default_content()
            iframe1 = school_driver.find_element("xpath", "//*/iframe[@allowtransparency='true']")
            school_driver.switch_to.frame(iframe1)
            bp.sleep(2)
            bp.click(("xpath", "//*[@id='uploadTemplete']"))
            bp.sleep(2)
            bp.click(("xpath", "//*[@id='postSure']"))
            bp.sleep(2)
            bp.click(("xpath", "//*[@id='createApplyBtn']"))
            bp.sleep(1)
            message4 = bp.get_text_by_wait(("xpath", "//*/div[@type='dialog']/div"))
            if message4 == "操作成功":
                print("智慧校园-评教-自动化发布评教活动,测试通过 ！")
                bp.sleep(3)
                bp.quit()
            else:
                raise AssertionError("智慧校园-评教-自动化发布评教活动,测试失败！" + message4)
        else:
            raise AssertionError("评教发起失败，" + message3)