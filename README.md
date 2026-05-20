# Playwright-Pytest-POM 全栈 UI 自动化测试框架

本项目是一款基于 **Playwright** + **Pytest** + **POM (Page Object Model)** 设计模式打造的 Web 端 UI 自动化测试框架。项目采用数据驱动（DDT）思想，集成了测试报告工具 Allure，具备高内聚低耦合、易扩展、运行稳定的企业级工程特性。

## 🚀 项目核心亮点
* **设计模式 (POM)**：将页面元素定位与业务操作逻辑深度解耦，大幅降低因前端页面改版导致的脚本维护成本。
* **数据驱动 (DDT)**：测试数据完全抽离至 `data/login_data.yaml` 文件中。利用 Pytest 参数化技术，实现“一套代码，百种场景”的敏捷测试。
* **稳定性调优 (Anti-Flaky)**：针对跨境/弱网环境进行深度调优。放弃死等图片加载的传统策略，采用 `domcontentloaded` 异步加载机制，使框架运行效率提升近 **40%**。
* **全彩质量看板**：无缝对接 Allure Test Report 插件，生成具备执行趋势、通过率及多维度统计的数据看板。

## 📂 项目目录结构说明
```text
Playwright_Auto_Framework/
│
├── config/                 # 配置文件目录
│   └── config.yaml         # 全局环境配置（如基础URL等）
│
├── data/                   # 测试数据目录
│   └── login_data.yaml     # 登录模块测试用例数据集（DDT）
│
├── pages/                  # Page Object 页面对象层
│   ├── base_page.py        # 核心基类（封装底层显式等待、页面交互动作）
│   └── login_page.py       # 登录页面业务逻辑与元素定位器
│
├── tests/                  # Test Cases 测试用例层
│   ├── conftest.py         # Pytest 全局夹具（管理浏览器及页面生命周期）
│   └── test_login.py       # 数据驱动的登录测试脚本
│
├── pytest.ini              # Pytest 框架运行控制配置文件
└── .gitignore              # Git 提交过滤配置文件