# conftest.py
import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def browser_page():
    """
    这是一个 Pytest 夹具 (Fixture)
    每次运行一个测试用例前，它都会自动启动浏览器
    """
    # 1. 启动 Playwright 驱动发动机
    with sync_playwright() as p:
        # 2. 启动 Chromium 浏览器 
        # headless=False 意味着我们要“看得见”浏览器弹出来。如果是 True，浏览器就会在后台静默运行
        # slow_mo=500 意思是让每个自动化动作强制减速 500 毫秒，方便我们肉眼观察代码是怎么操作的
        browser = p.chromium.launch(headless=False, slow_mo=500)
        
        # 3. 打开一个新标签页
        context = browser.new_context()
        page = context.new_page()
        
        # 4. 把这个标签页“借给”测试用例使用
        yield page
        
        # 5. 测试用例跑完之后，代码会自动回到这里，把浏览器安全的关闭
        context.close()
        browser.close()