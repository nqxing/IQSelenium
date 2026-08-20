# -*- coding: utf-8 -*-
"""
天蛙综评-用户管理-新增老师学生 测试
对应 Python: AddTeacher.py
"""
import os
import pytest

from config.config import (TW_PC_URL, TW_USER_ADMIN, TW_USER_TEACHER, TW_PASSWORD,
                           PROJECT_ROOT)
from pages.tw.user_login_page import UserLoginPage
from pages.tw.add_teacher_page import AddTeacherPage
from common.logger import get_logger

log = get_logger("test_add_teacher")


@pytest.mark.tw
class TestAddTeacher:
    def test_add_teacher_and_student(self, tw_driver):
        login = UserLoginPage(tw_driver)
        page = AddTeacherPage(tw_driver)

        # 1 管理员登录
        login.login_pc(TW_PC_URL, TW_USER_ADMIN, TW_PASSWORD)

        # 2 点击用户管理-老师管理
        page.click(page.user_mgmt)
        page.sleep(1)
        page.click(page.teacher_mgmt)
        page.sleep(1)
        # 3 新增老师
        page.click(page.add_teacher_btn)
        page.sleep(1)
        page.input_text(page.teacher_name_input, "老师姓名2018")
        page.click(page.teacher_sex_span)
        page.click(page.teacher_sex_li)
        page.sleep(1)
        page.input_text(page.teacher_phone_input, "13500000000")
        # 年段长管理年级
        page.click(page.grade_span)
        page.click(page.grade_li)
        page.sleep(1)
        # 班主任管理班级
        page.click(page.class_input)
        page.click(page.class_div)
        page.click(page.class_li)
        page.sleep(1)
        # 任教学科
        page.click(page.subject_span)
        yuwens = page.driver.find_elements("xpath", page.subject_yuwen_xpath)
        if len(yuwens) >= 3:
            yuwens[2].click()
        else:
            yuwens[-1].click()
        page.sleep(1)
        # 任教班级
        page.click(page.class2_span)
        page.click(page.class2_div)
        page.click(page.class2_li)
        page.sleep(1)
        # 保存
        page.click(page.teacher_save_btn)
        page.sleep(4)

        # 4 查询老师并删除
        page.input_text(page.teacher_search_input, "老师姓名2018")
        page.click(page.search_btn)
        page.sleep(1)
        page.click(page.teacher_delete_btn)
        page.sleep(1)
        page.click(page.confirm_delete)
        page.sleep(2)

        # 5 学生管理-新增学生
        page.click(page.student_mgmt)
        page.sleep(3)
        page.click(page.add_student_btn)
        page.sleep(1)
        page.input_text(page.student_name_input, "学生姓名2018")
        page.input_text(page.student_id_input, "20240000001")
        page.click(page.student_sex_div)
        page.sleep(1)
        page.click(page.student_sex_li)
        page.sleep(1)
        page.click(page.student_grade_div)
        page.click(page.student_grade_li)
        page.sleep(1)
        page.click(page.student_class_div)
        page.click(page.student_class_li)
        page.sleep(1)
        page.input_text(page.student_seat_input, "100")
        page.sleep(1)
        page.click(page.student_save_btn)
        page.sleep(2)

        # 6 查询学生并删除
        page.input_text(page.student_search_input, "学生姓名2018")
        page.sleep(1)
        page.click(page.search_btn)
        page.sleep(2)
        page.click(page.student_delete_btn)
        page.sleep(3)
        page.click(page.confirm_delete)
        page.sleep(3)

        # 7 老师登录并修改头像
        login.login_pc(TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD)
        page.click(page.avatar_img)
        page.sleep(2)
        page.click(page.avatar_tab)
        page.sleep(2)
        img_path = os.path.join(PROJECT_ROOT, "..", "images", "head1.png")
        page.input_text(page.avatar_file_input, os.path.abspath(img_path))
        page.sleep(5)
        page.click(page.upload_btn)
        page.sleep(5)

        log.info("天蛙综评，用户管理，测试通过！")
        page.sleep(5)
        page.quit()