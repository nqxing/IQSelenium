# -*- coding: utf-8 -*-
"""
天蛙综评 - 活动课程-发布活动课程 页面对象
对应 Python: ActivityTeacher.py
"""
import os
from selenium.webdriver.common.by import By

from common.base_page import BasePage
from common.read_data import today, tomorrow
from config.config import PROJECT_ROOT


class ActivityTeacherPage(BasePage):
    """老师发布活动课程"""
    rels_btn = (By.CSS_SELECTOR, "button.relsBtn")                  # 我要发布
    template_img = (By.XPATH, "//*[@id='app']/div/div[1]/div[2]/div/div/div/div[2]/div/ul/li[1]/img")
    next_btn = (By.CSS_SELECTOR, "button.ivu-btn.ivu-btn-primary")  # 下一步
    poster_img1 = (By.XPATH, "//*[@id='layout-content']/div/div/form/div[1]/div/div/div/img")
    poster_img2 = (By.XPATH, "//*[@id='layout-content']/div/div/div[2]/div[2]/div/div/div[2]/div/ul/li[2]/img")
    name_input = (By.XPATH, "//*/input[@placeholder='活动课程名称，不超过20字']")
    activity_type = (By.XPATH, "//*[@id='layout-content']/div/div/form/div[3]/div/div")
    activity_type_li = (By.XPATH, "//*[@id='layout-content']/div/div/form/div[3]/div/div/div[2]/ul[2]/li[1]")
    start_time = (By.XPATH, "//*/input[@placeholder='开始时间']")
    end_time = (By.XPATH, "//*/input[@placeholder='结束时间']")
    publish_org = (By.XPATH, "//*/input[@placeholder='发布机构']")
    join_way = (By.XPATH, "//*[@id='layout-content']/div/div/form/div[9]/div/div/div[1]/div/span")
    join_way_li = (By.XPATH, "//*[@id='layout-content']/div/div/form/div[9]/div/div/div[2]/ul[2]/li[2]")
    detail_area = (By.XPATH, "//*[@id='layout-content']/div/div/form/div[17]/div/div/div/div[1]/div[2]")
    detail_textarea = (By.XPATH, "//*[@id='layout-content']/div/div/form/div[17]/div/div/div/div[2]/div[1]/textarea")
    add_img_btn = (By.XPATH, "//*[@id='layout-content']/div/div/form/div[17]/div/div/div/div/div[1]/span")
    img_input = (By.XPATH, "//*[@id='layout-content']/div/div/form/div[17]/div/div/div/div[2]/div[1]/div[1]/div/div/input")
    submit_btn = (By.CSS_SELECTOR, "button.submit-btn")            # 发布
    success_msg = (By.XPATH, "//*/div[text()='操作成功']")

    def publish_activity(self, url, username, password, user_login_page):
        """对应 ActivityTeacher.main 完整流程"""
        user_login_page.login_pc(url, username, password)
        # 打开活动课程
        self.get(url.rstrip("/") + "/#/activity/index")
        self.sleep(3)
        self.click(self.rels_btn)
        self.sleep(2)
        # 选择课程模板
        self.click(self.template_img)
        self.sleep(2)
        self.click(self.next_btn)
        self.sleep(2)
        # 选择海报
        self.click(self.poster_img1)
        self.sleep(2)
        self.click(self.poster_img2)
        self.sleep(2)
        # 名称
        date_str = today().replace("-", "")
        self.input_text(self.name_input, "老师活动课程模板" + today_string())
        # 活动类型
        self.click(self.activity_type)
        self.click(self.activity_type_li)
        self.sleep(2)
        # 开始/结束时间
        self.input_text(self.start_time, today())
        self.sleep(1)
        self.input_text(self.end_time, tomorrow())
        self.sleep(1)
        # 发布机构
        self.input_text(self.publish_org, "福建省")
        self.sleep(1)
        # 参与方式 - 报名参与
        self.click(self.join_way)
        self.sleep(2)
        self.click(self.join_way_li)
        self.sleep(2)
        # 活动详情
        self.click(self.detail_area)
        self.sleep(1)
        self.input_text(self.detail_textarea, "填写活动详情")
        self.sleep(2)
        # 添加图片
        self.click(self.add_img_btn)
        self.sleep(2)
        img_path = os.path.join(PROJECT_ROOT, "..", "images", "ly.png")
        self.input_text(self.img_input, os.path.abspath(img_path))
        self.sleep(2)
        # 发布
        self.click(self.submit_btn)
        self.sleep(2)
        # 判断是否成功
        try:
            msg = self.get_text(self.success_msg)
            if msg == "操作成功":
                print("活动课程发布成功！")
            self.sleep(3)
        except Exception:
            print("活动课程发布失败！")
        self.sleep(5)