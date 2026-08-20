# -*- coding: utf-8 -*-
"""
项目执行入口
1、依次运行 天蛙综评 全部测试用例
2、依次运行 智慧校园 全部测试用例
运行方式: python run.py [--suite tw|school|all]
"""
import argparse
import os
import time
import traceback
import sys

from common.logger import get_logger, logger_dir
from common.read_data import write_log_file
from config.config import get_config

logger = get_logger("run")


def run_suite(pytest_args):
    """运行指定 pytest 测试套件"""
    import pytest
    return pytest.main(pytest_args)


def main():
    parser = argparse.ArgumentParser(description="IQ自动化测试框架执行入口")
    parser.add_argument("--suite", choices=["tw", "school", "all"], default="all",
                        help="要执行的测试套件: tw=天蛙综评, school=智慧校园, all=全部")
    parser.add_argument("--alluredir", default=None, help="Allure 报告输出目录")
    args = parser.parse_args()

    cfg = get_config()
    project_root = cfg["project_root"]
    os.chdir(project_root)

    exit_code = 0
    if args.suite in ("tw", "all"):
        exit_code = run_suite(["-s", "-v",
                               os.path.join(project_root, "testcases", "tw")])
    if args.suite in ("school", "all") and exit_code == 0:
        exit_code = run_suite(["-s", "-v",
                               os.path.join(project_root, "testcases", "school")])

    logger.info("全部测试执行结束!")
    sys.exit(exit_code)


if __name__ == "__main__":
    main()