# -*- coding: utf-8 -*-
"""
全局配置
含: 项目根路径、浏览器驱动、各环境登录地址、各套件账号密码、文件数据目录
"""
import os

# 项目根目录 (IQSelenium_Python)
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 使用 Selenium Manager 自动下载/匹配驱动 或 手动指定本地驱动路径
DRIVER_URL = r"\Tools\chromedriver_v67.exe"
# 以相对项目根路径组合出驱动绝对路径
CHROME_DRIVER_PATH = os.path.join(
    os.path.dirname(PROJECT_ROOT), "Tools", "chromedriver_v67.exe")

# ---------------- 天蛙综评 ----------------
TW_PC_URL = "http://tw-web.example.com/"       # 天蛙PC端登录地址
TW_APP_URL = "http://tw-app.example.com/"   # 天蛙微信端登录地址
TW_USER_ADMIN = "admin_user"        # 天蛙管理员账号
TW_USER_TEACHER = "teacher_zhang"      # 天蛙老师账号
TW_USER_STUDENT = "student_wang"       # 天蛙学生账号
TW_USER_STUDENT1 = "student_wang"      # 学生账号1
TW_USER_STUDENT2 = "wenming"      # 学生账号2 (写实记录测试)
TW_CHILD_NAME = "张小明"            # 天蛙学生名字
TW_USER_PARENT = "18900000000"    # 天蛙家长账号
TW_PASSWORD = "123456"            # 天蛙登录密码
READ_ISBN = "9780000000000"       # 阅读书籍ISBN号

# ---------------- 智慧校园 ----------------
SCHOOL_URL = "http://school-web.example.com"       # 智慧校园主测试地址
SCHOOL_URL_DEV = "http://school-test.example.com"    # 智慧校园选课测试地址
SCHOOL_ADMIN = ("admin", "123456")
SCHOOL_EDUCATION_NUMBER = "10010055"               # 新增学生-学籍号(base)
SCHOOL_STUDENT_NUMBER = "学号10055"                # 新增学生-学号
SCHOOL_MOBILE = "13000000001"                      # 新增学生-手机号

# ---------------- 数据文件路径 (data 目录) ----------------
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
FILE_TEST_XLSX = os.path.join(DATA_DIR, "test.xlsx")     # 选课学生账号文件
FILE_COURSE_1_TXT = os.path.join(DATA_DIR, "1.txt")      # 时间优先选课课程清单
FILE_COURSE_2_TXT = os.path.join(DATA_DIR, "2.txt")      # 选课点选课课程清单
FILE_COURSE_3_TXT = os.path.join(DATA_DIR, "3.txt")      # 平行志愿选课课程清单

# ---------------- 截图 / 报告目录 ----------------
SCREENSHOT_DIR = os.path.join(os.path.dirname(PROJECT_ROOT), "Screenshots")
REPORT_DIR = os.path.join(PROJECT_ROOT, "reports")
LOG_DIR = os.path.join(PROJECT_ROOT, "log")


def get_config():
    """返回全部配置的字典, 供公共方法/测试用例使用"""
    return {
        "project_root": PROJECT_ROOT,
        "driver_url": CHROME_DRIVER_PATH,
        "tw_pc_url": TW_PC_URL,
        "tw_app_url": TW_APP_URL,
        "tw_user_admin": TW_USER_ADMIN,
        "tw_user_teacher": TW_USER_TEACHER,
        "tw_user_student": TW_USER_STUDENT,
        "tw_user_student1": TW_USER_STUDENT1,
        "tw_user_student2": TW_USER_STUDENT2,
        "tw_child_name": TW_CHILD_NAME,
        "tw_user_parent": TW_USER_PARENT,
        "tw_password": TW_PASSWORD,
        "read_isbn": READ_ISBN,
        "school_url": SCHOOL_URL,
        "school_url_dev": SCHOOL_URL_DEV,
        "school_admin": SCHOOL_ADMIN,
        "school_education_number": SCHOOL_EDUCATION_NUMBER,
        "school_student_number": SCHOOL_STUDENT_NUMBER,
        "school_mobile": SCHOOL_MOBILE,
        "data_dir": DATA_DIR,
        "file_test_xlsx": FILE_TEST_XLSX,
        "file_course_1_txt": FILE_COURSE_1_TXT,
        "file_course_2_txt": FILE_COURSE_2_TXT,
        "file_course_3_txt": FILE_COURSE_3_TXT,
        "screenshot_dir": SCREENSHOT_DIR,
        "report_dir": REPORT_DIR,
        "log_dir": LOG_DIR,
    }