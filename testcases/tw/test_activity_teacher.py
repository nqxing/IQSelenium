# -*- coding: utf-8 -*-
"""
天蛙综评-活动课程-发布活动课程 测试
对应 Python: ActivityTeacher.py (All.py 中第一个执行)
"""
import pytest

from config.config import (TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD)
from pages.tw.user_login_page import UserLoginPage
from pages.tw.activity_teacher_page import ActivityTeacherPage
from common.logger import get_logger

log = get_logger("test_activity_teacher")


@pytest.mark.tw
class TestActivityTeacher:
    def test_publish_activity(self, tw_driver):
        """发布活动课程"""
        login_page = UserLoginPage(tw_driver)
        activity_page = ActivityTeacherPage(tw_driver)
        activity_page.publish_activity(TW_PC_URL, TW_USER_TEACHER, TW_PASSWORD, login_page)
        log.info("天蛙-活动课程-发布活动课程 测试通过!")