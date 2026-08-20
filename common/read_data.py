# -*- coding: utf-8 -*-
"""
公共方法: 数据读取/日期处理/日志文件写入
对应 Python 版 DateUtil.py / FileUtil.py
"""
import os
from datetime import datetime, timedelta
import time

from common.logger import get_logger

log = get_logger("data")


# =========================================================
# 日期时间工具 (对应 DateUtil.py)
# =========================================================

def today_string():
    """今天日期字符串 yyyyMMddHHmmss"""
    return datetime.now().strftime("%Y%m%d%H%M%S")


def today_string2():
    """今天日期字符串 yyyy-MM-dd HH:mm:ss"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def today_string3():
    """当前时间 +2小时 yyyy-MM-dd HH:mm:ss"""
    return (datetime.now() + timedelta(hours=2)).strftime("%Y-%m-%d %H:%M:%S")


def today_string4():
    """当前时间 +5分钟 yyyy-MM-dd HH:mm:ss"""
    return (datetime.now() + timedelta(minutes=5)).strftime("%Y-%m-%d %H:%M:%S")


def today_string5():
    """当前时间 时分秒 HHmmss"""
    return datetime.now().strftime("%H%M%S")


def today_string6():
    """当前时间 +10秒 yyyy-MM-dd HH:mm:ss"""
    return (datetime.now() + timedelta(seconds=10)).strftime("%Y-%m-%d %H:%M:%S")


def today():
    """今天日期字符串 yyyy-MM-dd"""
    return datetime.now().strftime("%Y-%m-%d")


def tomorrow():
    """明天 日期字符串 yyyy-MM-dd"""
    return (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")


def after_tomorrow():
    """后天 日期字符串 yyyy-MM-dd"""
    return (datetime.now() + timedelta(days=2)).strftime("%Y-%m-%d")


# =========================================================
# 日志文件工具 (对应 FileUtil.py: 写入 log 目录 txt)
# =========================================================

def write_log_file(file_name, content, log_dir=None):
    """
    将内容追加写入 log/<file_name>.txt
    :param file_name: 日志文件名(不含后缀)
    :param content:   写入内容(会自动追加换行)
    :param log_dir:   日志目录, 默认 LOG_DIR (见 config)
    """
    from config.config import LOG_DIR
    log_dir = log_dir or LOG_DIR
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    file_path = os.path.join(log_dir, file_name + ".txt")
    with open(file_path, "a", encoding="utf-8") as f:
        f.write(content + "\n")
    return True


def read_txt_lines(file_path):
    """按行读取文本文件, 过滤空行"""
    lines = []
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
    return lines


def read_test_xlsx(file_path, row=0, cols=None, sheet=0):
    """
    读取测试数据 test.xlsx 中的账号密码 (第一列为账号, 第二列为密码)
    :param file_path: xlsx 文件路径
    :param row: 行索引 (从0开始)
    :param cols: 要读取的列, 默认 [0, 1]
    :param sheet: sheet 索引
    :return: 各列值组成的列表
    """
    try:
        import openpyxl
    except ImportError:
        log.error("请先安装 openpyxl: pip install openpyxl")
        raise

    wb = openpyxl.load_workbook(file_path)
    ws = wb.worksheets[sheet]
    cols = cols or [0, 1]
    values = []
    for c in cols:
        cell = ws.cell(row=row + 1, column=c + 1)
        val = cell.value
        values.append(str(int(val)) if isinstance(val, float) else (str(val) if val else ""))
    return values


def write_test_xlsx(file_path, row_data, row=0, sheet=0):
    """
    将选课结果写回 test.xlsx 对应行 (Keep 原 Python 逻辑: 先读后写覆盖)
    :param file_path: xlsx 文件路径
    :param row_data:  要写入的单元格值列表
    :param row:       目标行索引
    :param sheet:     sheet 索引
    """
    workbook = None
    try:
        import openpyxl
    except ImportError:
        log.error("请先安装 openpyxl: pip install openpyxl")
        raise

    wb = openpyxl.load_workbook(file_path)
    ws = wb.worksheets[sheet]
    for i, val in enumerate(row_data):
        ws.cell(row=row + 1, column=i + 1, value=val)
    wb.save(file_path)


# =========================================================
# 浏览器驱动工具
# =========================================================

def get_driver(headless=False, driver_path=None):
    """
    创建 Chrome WebDriver
    :param headless:     是否无头模式
    :param driver_path:  手动指定 chromedriver 路径 (推荐使用 Selenium Manager 自动匹配)
    :return: WebDriver
    """
    from selenium import webdriver
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    if headless:
        options.add_argument("--headless")
    # 兼容老版本 selenium 配置驱动路径 / 新版本自动管理驱动
    try:
        if driver_path:
            service = webdriver.ChromeService(executable_path=driver_path)
            return webdriver.Chrome(service=service, options=options)
        return webdriver.Chrome(options=options)
    except TypeError:
        # selenium 4.6+ 直接用 options
        return webdriver.Chrome(options=options)