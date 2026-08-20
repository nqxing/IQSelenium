# -*- coding: utf-8 -*-
"""
天蛙综评-操行评价-班级集体评价 测试
对应 Python: BehaviorClassSs.py
"""
import pytest

from config.config import TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD
from pages.tw.user_login_page import UserLoginPage
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_behavior")


@pytest.mark.tw
class TestBehaviorClass:
    evaluate_one = "测试0823-1"
    eva_name = "张小明"

    def test_class_evaluate(self, tw_driver):
        login = UserLoginPage(tw_driver)
        bp = BasePage(tw_driver)
        login.login_pc_by_url(TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD)
        # 打开操行评价-班级集体评价
        tw_driver.get(TW_PC_URL + "/#/behavior/myEval?type=class")
        bp.sleep(2)
        # 点击高三一班
        bp.click(("xpath", "//*/div[text()='高三']/../ul[1]/li"))
        bp.sleep(1)
        # 点击评价项
        bp.click(("xpath", "//*/li[text()='%s']" % self.evaluate_one))
        bp.sleep(1)
        # 评价人次 - 第一个添加按钮
        bp.click(("css selector", "ul > li:nth-child(1) > div > div:nth-child(4) > div:nth-child(1) > div:nth-child(1)"))
        bp.is_visible(("xpath", "//*/input[@placeholder='姓名']")).send_keys(self.eva_name)
        bp.is_visible(("xpath", "//*/span[text()='搜索']")).click()
        bp.sleep(1)
        # 全选第一个checkbox
        boxes = tw_driver.find_elements("xpath", "//*/input[@type='checkbox']")
        boxes[0].click()
        bp.is_visible(("xpath", "//*/span[text()='添加']")).click()
        bp.sleep(1)
        # 评价效果
        bp.is_visible(("css selector", "ul > li > div > div.evalSqure.evalSqure_not")).click()
        bp.sleep(1)
        bp.is_visible(("xpath", "//*/span[text()='提交评价']")).click()
        bp.sleep(1)
        # 判断
        msg = bp.is_visible(("xpath", "//*/div[@class='ivu-notice-desc']")).text
        if msg == "操作成功":
            print("评价成功~~")
        else:
            print("评价失败，%s" % msg)
        # 打开我的班级动态
        tw_driver.get(TW_PC_URL + "//#/behavior/classEvaluate")
        bp.sleep(2)
        bp.is_visible(("xpath", "//*/span[contains(text(), '条/页')]")).click()
        bp.sleep(1)
        bp.is_visible(("xpath", "//*/li[contains(text(), '40')]")).click()
        bp.sleep(2)
        # 人次申诉
        bp.click(("xpath", "//*/li[contains(text(), '" + self.evaluate_one + "-人次')]/../li[5]/button[2]"))
        bp.sleep(1)
        bp.input_text(("xpath", "//*/textarea[@placeholder='填写申诉理由']"),
                      self.evaluate_one + "-人次，提交的申诉理由~~")
        bp.is_visible(("xpath", "//*/span[text()='保存']")).click()
        bp.sleep(1)
        # 效果申诉
        bp.click(("xpath", "//*/li[contains(text(), '"
                  + self.evaluate_one + "-效果')]/../li[5]/button[2]"))
        bp.sleep(1)
        bp.input_text(("xpath", "//*/textarea[@placeholder='填写申诉理由']"),
                      self.evaluate_one + "-效果，提交的申诉理由~~")
        bp.is_visible(("xpath", "//*/span[text()='保存']")).click()
        log.info("程序执行完毕~~申诉发起成功")
        bp.quit()