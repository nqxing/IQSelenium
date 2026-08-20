# -*- coding: utf-8 -*-
"""
天蛙综评 - 新增老师学生 页面对象 (对应 AddTeacher.py)
"""
from selenium.webdriver.common.by import By
from common.base_page import BasePage
from common.read_data import today


class AddTeacherPage(BasePage):
    """新增老师/学生并进行删除验证、老师登录修改头像"""

    # 用户管理
    user_mgmt = (By.XPATH, "//*[@id='submenu_3']/div")
    teacher_mgmt = (By.XPATH, "//*/li[text()='老师管理']")
    add_teacher_btn = (By.XPATH, "//*/span[text()='新增老师']")
    teacher_name_input = (By.XPATH, "//*/input[@placeholder='请输入老师姓名']")
    teacher_sex_span = (By.XPATH, "//*[@id='layout-content-main']/div/div[2]/div[5]/div/div/div/div[2]/div/form/div[2]/div/div/div[1]/div/span")
    teacher_sex_li = (By.XPATH, "//*/li[text()='男']")
    teacher_phone_input = (By.XPATH, "//*/input[@placeholder='输入手机']")
    grade_span = (By.XPATH, "//*[@id='layout-content-main']/div/div[2]/div[5]/div/div/div/div[2]/div/form/div[4]/div/div/div[1]/div/span")
    grade_li = (By.XPATH, "//*[@id='layout-content-main']/div/div[2]/div[5]/div/div/div/div[2]/div/form/div[4]/div/div/div[2]/ul[2]/li[1]")
    class_input = (By.XPATH, "//*[@id='layout-content-main']/div/div[2]/div[5]/div/div/div/div[2]/div/form/div[3]/div/div/input")
    class_div = (By.XPATH, "//*[@id='layout-content-main']/div/div[2]/div[5]/div/div/div/div[2]/div/form/div[5]/div/div/div[1]/div")
    class_li = (By.XPATH, "//*[@id='layout-content-main']/div/div[2]/div[5]/div/div/div/div[2]/div/form/div[5]/div/div/div[2]/ul[2]/li[1]/ul/li/li[1]")
    subject_span = (By.XPATH, "//*[@id='layout-content-main']/div/div[2]/div[5]/div/div/div/div[2]/div/form/div[6]/div/div/div[1]/div/span")
    # 语文在列表里选
    subject_yuwen_xpath = "//*/li[text()='语文']"
    # 任教班级
    class2_span = (By.XPATH, "//*[@id='layout-content-main']/div/div[2]/div[5]/div/div/div/div[2]/div/form/div[7]/div/div/div[1]/div/span")
    class2_div = (By.XPATH, "//*[@id='layout-content-main']/div/div[2]/div[5]/div/div/div/div[2]/div/form/div[7]/div/div")
    class2_li = (By.XPATH, "//*[@id='layout-content-main']/div/div[2]/div[5]/div/div/div/div[2]/div/form/div[7]/div/div/div[2]/ul[2]/li[1]/ul/li/li[1]")
    teacher_save_btn = (By.XPATH, "//*[@id='layout-content-main']/div/div[2]/div[5]/div/div/div/div[2]/div/div/button[2]")
    teacher_search_input = (By.XPATH, "//*/input[@placeholder='老师名称']")
    search_btn = (By.XPATH, "//*/span[text()='搜索']")
    teacher_delete_btn = (By.XPATH, "//*[@id='layout-content-main']/div/div[2]/div[1]/div/div[5]/div[2]/table/tbody/tr[1]/td[1]/div/div/button[2]")
    confirm_delete = (By.XPATH, "/html/body/div[5]/div[2]/div/div/div/div/div[2]/button[2]")
    # 学生管理
    student_mgmt = (By.XPATH, "//*/li[text()='学生管理']")
    add_student_btn = (By.XPATH, "//*/span[text()='新增学生']")
    student_name_input = (By.XPATH, "//*/input[@placeholder='请输入学生姓名']")
    student_id_input = (By.XPATH, "//*/input[@placeholder='请输入学籍号']")
    student_sex_div = (By.XPATH, "//*[@id='layout-content-main']/div/div[6]/div/div/div/div[2]/div/form/div[4]/div/div")
    student_sex_li = (By.XPATH, "//*[@id='layout-content-main']/div/div[6]/div/div/div/div[2]/div/form/div[4]/div/div/div[2]/ul[2]/li[1]")
    student_grade_div = (By.XPATH, "//*[@id='layout-content-main']/div/div[6]/div/div/div/div[2]/div/form/div[5]/div/div")
    student_grade_li = (By.XPATH, "//*[@id='layout-content-main']/div/div[6]/div/div/div/div[2]/div/form/div[5]/div/div/div[2]/ul[2]/li[1]")
    student_class_div = (By.XPATH, "//*[@id='layout-content-main']/div/div[6]/div/div/div/div[2]/div/form/div[6]/div/div")
    student_class_li = (By.XPATH, "//*[@id='layout-content-main']/div/div[6]/div/div/div/div[2]/div/form/div[6]/div/div/div[2]/ul[2]/li[1]")
    student_seat_input = (By.XPATH, "//*/input[@placeholder='请输入座位号']")
    student_save_btn = (By.XPATH, "//*[@id='layout-content-main']/div/div[6]/div/div/div/div[2]/div/div/button[1]")
    student_search_input = (By.XPATH, "//*/input[@placeholder='学生名称']")
    student_delete_btn = (By.XPATH, "//*[@id='layout-content-main']/div/div[2]/div/div[5]/div[2]/table/tbody/tr/td[1]/div/div/button[3]")
    # 头像修改
    avatar_img = (By.XPATH, "//*[@id='app']/div/div[2]/div[1]/div[1]/div[2]/div/img")
    avatar_tab = (By.XPATH, "//*[@id='layout-content-main']/div/div/div[1]/div/div/div/div[3]")
    avatar_file_input = (By.XPATH, "//*[@id='inputImage']")
    upload_btn = (By.XPATH, "//*[@id='uplogo']")