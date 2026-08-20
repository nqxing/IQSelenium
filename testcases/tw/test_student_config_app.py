# -*- coding: utf-8 -*-
"""
天蛙综评-APP 学生个人中心,头像 测试
对应 Python: StudentConfigApp.py
"""
import os
import pytest
from selenium.webdriver.common.by import By

from config.config import TW_APP_URL, TW_USER_STUDENT, TW_PASSWORD, PROJECT_ROOT
from common.base_page import BasePage
from common.logger import get_logger

log = get_logger("test_student_config")


def get_driver_with_mobile():
    """带移动模拟的 Chrome 驱动 (iPhone 6)"""
    from selenium import webdriver
    mobile_emulation = {"deviceName": "iPhone 6"}
    options = webdriver.ChromeOptions()
    options.add_experimental_option("mobileEmulation", mobile_emulation)
    return webdriver.Chrome(options=options)


@pytest.mark.tw
class TestStudentConfigApp:
    def test_student_config(self, tw_driver):
        # 使用独立的移动模拟驱动, 不影响共享的 tw_driver
        driver = get_driver_with_mobile()
        bp2 = BasePage(driver)
        driver.get(TW_APP_URL)
        bp2.sleep(2)
        driver.find_element(By.XPATH, "/html/body/div[1]/p/a[1]").click()
        bp2.sleep(2)
        driver.find_element(By.XPATH, "//*[@id='app']/div/div/div[1]/div/div/input").send_keys(TW_USER_STUDENT)
        driver.find_element(By.XPATH, "//*[@id='app']/div/div/div[2]/div/div/input").send_keys(TW_PASSWORD)
        bp2.sleep(2)
        driver.find_element(By.XPATH, "//*[@id='app']/div/div/div[4]").click()
        bp2.sleep(7)
        driver.find_element(By.XPATH, "//*[@id='app']/div/div[2]/div[4]/p").click()
        bp2.sleep(2)
        driver.find_element(By.XPATH, "//*[@id='app']/div/div[1]/div/div[2]/div/div[3]/a[1]/div[2]/p").click()
        bp2.sleep(1)
        driver.find_element(By.XPATH, "//*[@id='headSrc']/div[2]").click()
        bp2.sleep(1)
        img = os.path.join(PROJECT_ROOT, "..", "images", "head2.png")
        driver.find_element(By.XPATH, "//*[@id='uploaderInput']").send_keys(os.path.abspath(img))
        bp2.sleep(2)
        driver.find_element(By.XPATH, "//*[@id='saveBtn']").click()
        bp2.sleep(3)
        # 修改住址
        driver.find_element(By.XPATH, "//*[@id='setAddress']").click()
        addr = driver.find_element(By.XPATH, "//*[@id='loginName']")
        addr.clear()
        addr.send_keys("福建省福州鼓楼区20250102")
        bp2.sleep(1)
        driver.find_element(By.XPATH, "//*[@id='submit']").click()
        bp2.sleep(2)
        log.info("天蛙综评，APP学生个人中心, 测试通过！")
        bp2.sleep(5)
        driver.quit()