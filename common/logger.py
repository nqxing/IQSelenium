# -*- coding: utf-8 -*-
"""
日志工具: 输出到控制台 + 写入 log 目录
保持与原 Python 项目 log 目录中的习惯一致(按日期生成 txt 日志)
"""
import logging
import os
import time
from logging.handlers import RotatingFileHandler

from config.config import LOG_DIR


def _ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)


def get_logger(name="auto_test", log_dir=None, level=logging.INFO):
    """
    获取日志对象
    :param name: 日志对象名称
    :param log_dir: 日志目录; 默认 LOG_DIR
    :param level: 日志级别
    :return: logger
    """
    log_dir = log_dir or LOG_DIR
    _ensure_dir(log_dir)

    logger = logging.getLogger(name)
    if logger.handlers:          # 避免重复添加 handler
        return logger
    logger.setLevel(level)
    logger.propagate = False

    fmt = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s",
                            datefmt="%Y-%m-%d %H:%M:%S")

    # 控制台输出
    console = logging.StreamHandler()
    console.setFormatter(fmt)
    logger.addHandler(console)

    # 文件输出: 天蛙自动化测试yyyymmddhhmmss.txt
    file_name = "{0}_{1}.log".format(name, time.strftime("%Y%m%d%H%M%S"))
    file_path = os.path.join(log_dir, file_name)
    file_handler = RotatingFileHandler(file_path, maxBytes=5 * 1024 * 1024,
                                       backupCount=3, encoding="utf-8")
    file_handler.setFormatter(fmt)
    logger.addHandler(file_handler)

    return logger


# 模块级默认 logger
log = get_logger("auto_test")