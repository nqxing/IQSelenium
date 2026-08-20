# -*- coding: utf-8 -*-
"""
pytest 全局配置
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "testcases"))

import pytest  # noqa: E402

from common.read_data import get_driver  # noqa: E402
from config.config import CHROME_DRIVER_PATH  # noqa: E402


@pytest.fixture(scope="session")
def chrome_driver():
    """会话级 driver: 整个测试过程复用同一个浏览器"""
    driver = get_driver(headless=False, driver_path=CHROME_DRIVER_PATH)
    yield driver
    try:
        driver.quit()
    except Exception:
        pass


@pytest.fixture()
def tw_driver(chrome_driver):
    """天蛙类测试 driver"""
    yield chrome_driver


@pytest.fixture()
def school_driver(chrome_driver):
    """智慧校园类测试 driver"""
    yield chrome_driver