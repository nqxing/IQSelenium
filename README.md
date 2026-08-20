# IQ Web 自动化测试框架 (Python)

#### 声明：本项目为 NQX 个人简历作品演示项目，请勿用于其他用途。

基于 **pytest + Selenium + Page Object Model (POM)** 搭建的 Web UI 自动化测试框架，
覆盖两个业务平台（综合素质评价系统 / 智慧校园系统）的 43 条测试用例。

> 本仓库用于 Python 自动化测试技能展示，测试环境与业务数据均为脱敏占位内容。

## 特性

- **Page Object 模式**：页面元素定位与业务操作封装在 `pages/`，用例只关心业务流程
- **BasePage 统一封装**：点击 / 输入 / 显式等待 / iframe 切换 / JS 去 readonly / 截图 / 文件上传
- **数据驱动**：学生账号存于 `data/test.xlsx`，课程清单存于 `data/*.txt`，登录凭据集中管理
- **多平台覆盖**：PC 端 + 移动端(微信 App 页面) + 桌面应用场景
- **日志与报告**：`common/logger.py` 输出控制台 + 文件日志，可接 Allure 报告
- **稳定性处理**：JS + Robot 处理日期控件 / 隐藏元素 / 操作系统文件选择框上传

## 目录结构

```
IQSelenium_Python/
├── run.py                  # 执行入口 (python run.py [--suite tw|school|all])
├── conftest.py             # pytest 全局 fixture (会话级复用浏览器)
├── pytest.ini              # marker 配置 (tw/school/slow/app)
├── requirements.txt        # 依赖清单
│
├── config/
│   ├── config.py           # 全部测试配置 (URL/账号/密码/路径) — 集中管理
│   └── config.yaml         # yaml 版配置
│
├── common/                 # 公共模块
│   ├── base_page.py        # BasePage: 定位/点击/输入/等待/frame/JS/截图
│   ├── logger.py           # 日志封装
│   └── read_data.py        # 日期工具/excel读写/文件读取/浏览器驱动
│
├── utils/                  # 工具集合
│   └── data_utils.py
│
├── data/                   # 测试数据 (xlsx 账号 + txt 课程清单)
│
├── pages/                  # Page Object
│   ├── tw/                 # 综合素质评价系统
│   └── school/             # 智慧校园系统
│
├── testcases/              # pytest 用例
│   ├── tw/                 # 27 条
│   └── school/             # 16 条
│
├── reports/                # Allure 报告输出
```

## 技术栈

| 模块 | 技术 |
|------|------|
| 测试框架 | pytest 7+ |
| 浏览器自动化 | Selenium 4+ (`WebDriverWait` / `ActionChains` / JS) |
| 数据解析 | openpyxl (xlsx) / PyYAML |
| 报告 | allure-pytest / 日志 |
| 文件上传 | pyautogui (系统级剪贴板+键盘) |

## 快速开始

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 运行全部用例
python run.py

# 3. 按模块运行
python run.py --suite tw        # 综合素质评价系统
python run.py --suite school    # 智慧校园系统

# 4. 直接使用 pytest
pytest -m tw                     # 只跑 marker=tw
pytest testcases/school -m school -s -v

# 5. 生成 Allure 报告
pytest --alluredir=reports/allure-results
allure serve reports/allure-results
```

## 框架设计要点

1. **POM 分层**：`BasePage` → 页面业务对象 → 用例；元素定位集中在页面对象，元素变更只改一处
2. **Driver 会话复用**：`conftest.py` 提供会话级 fixture，整套用例共享一个浏览器，贴近生产回归场景
3. **稳定等待**：`BasePage.get_text_by_wait` / `is_visible` 使用显式等待；对必须保留的旧页面 sleep 集中为 `bp.sleep()`
4. **数据与配置分离**：账号/密码/URL 全部集中在 `config/config.py`，测试数据在 `data/`
5. **跨端覆盖**：PC 浏览器 + 移动端 User-Agent/窗口缩放 + 多 iframe 层级、window 切换

## 说明

测试环境地址、账号密码均为脱敏占位（`*.example.com` / `admin_user` / `Demo@2024`），
实际运行前请在 `config/config.py` 中配置真实环境。