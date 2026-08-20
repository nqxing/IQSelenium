# -*- coding: utf-8 -*-
"""
页面对象基类 (POM)
统一封装 Selenium 常用方法: 定位、点击、输入、等待、获取文本、截图、frame切换、JS等。
对应 项目结构.md 中的 BasePage, 并覆盖原 Python 脚本所需的全部操作。
"""
import os
import time

from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.config import SCREENSHOT_DIR
from common.logger import get_logger

log = get_logger("base_page")


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    # ------------------------------------------------
    # 元素定位
    # ------------------------------------------------
    def find_element(self, locator, timeout=None):
        timeout = timeout or self.timeout
        delay = int(timeout)
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def find(self, by, value):
        from selenium.webdriver.common.by import By
        return self.driver.find_element(eval("By." + by), value)

    # ------------------------------------------------
    # 浏览器操作
    # ------------------------------------------------
    def get(self, url):
        self.driver.get(url)

    def maximize(self):
        self.driver.maximize_window()

    def back(self):
        self.driver.back()

    def refresh(self):
        self.driver.refresh()

    def close(self):
        self.driver.close()

    def quit(self):
        self.driver.quit()

    def switch_to_default(self):
        """切回主界面"""
        self.driver.switch_to.default_content()

    def switch_to_frame(self, frame=None):
        """切换 frame; frame 可以是 id/name/索引/元素"""
        self.driver.switch_to.frame(frame)

    def switch_to_window(self, index=0):
        handles = self.driver.window_handles
        if len(handles) > index:
            self.driver.switch_to.window(handles[index])

    # ------------------------------------------------
    # 基础操作
    # ------------------------------------------------
    def click(self, locator, timeout=None):
        elem = self.find_element(locator, timeout)
        elem.click()
        return elem

    def click_elements_index(self, by, value, index):
        """根据 css/xpath 定位到一组元素, 点击第 index 个"""
        elems = self.driver.find_elements(by, value)
        elems[index].click()

    def input_text(self, locator, text, clear=True, timeout=None):
        elem = self.find_element(locator, timeout)
        if clear:
            elem.clear()
        elem.send_keys(text)
        return elem

    def get_text(self, locator, timeout=None):
        return self.find_element(locator, timeout).text

    def get_element_text(self, locator, index=0):
        return self.find_elements(locator)[index].text

    def is_selected(self, locator, timeout=None):
        return self.find_element(locator, timeout).is_selected()

    def is_clickable(self, locator, timeout=None):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def is_visible(self, locator, timeout=None):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def get_text_by_wait(self, locator, timeout=None):
        """显示等待元素可见后取文本 (对应各用例中 wait.until(...).getText())"""
        return self.is_visible(locator, timeout).text

    # ------------------------------------------------
    # 等待
    # ------------------------------------------------
    def sleep(self, seconds):
        time.sleep(seconds)

    def wait_until(self, condition, timeout=None):
        return self.wait.until(condition)

    # ------------------------------------------------
    # JS / 日期控件 (处理 readonly 属性)
    # ------------------------------------------------
    def execute_js(self, script, *args):
        return self.driver.execute_script(script, *args)

    def remove_readonly_by_name(self, name):
        """移除指定 name 元素 readonly 属性"""
        self.execute_js(
            "var ele=document.getElementsByName(arguments[0])[0];"
            "ele.removeAttribute('readonly');", name)

    def remove_readonly_by_id(self, elem_id):
        """移除指定 id 元素 readonly 属性"""
        self.execute_js(
            "var ele=document.getElementById(arguments[0]);"
            "ele.removeAttribute('readonly');", elem_id)

    def set_value_by_id(self, elem_id, value):
        """直接通过 JS 设置元素 value (用于下拉/隐藏域)"""
        self.execute_js(
            "document.getElementById(arguments[0]).value=arguments[1];",
            elem_id, value)

    def get_element_count_by_js(self, selector):
        """JS: 统计选择器匹配元素数量 (对应 querySelectorAll(...).length)"""
        return self.execute_js(
            "return document.querySelectorAll(arguments[0]).length;", selector)

    def get_inner_html(self, selector, index):
        """JS: 获取一组元素中第 index 个的 innerHTML"""
        return self.execute_js(
            "var els=document.querySelectorAll(arguments[0]);"
            "return els[arguments[1]].innerHTML;", selector, index)

    # ------------------------------------------------
    # 截图
    # ------------------------------------------------
    def screenshot(self, file_name="截图"):
        if not os.path.exists(SCREENSHOT_DIR):
            os.makedirs(SCREENSHOT_DIR)
        ts = time.strftime("%Y-%m-%d %H-%M-%S")
        fp = os.path.join(SCREENSHOT_DIR, "{0}_{1}.png".format(file_name, ts))
        self.driver.save_screenshot(fp)
        log.info("截图保存: {0}".format(fp))
        return fp