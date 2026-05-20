# pages/base_page.py
from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        """
        初始化方法：把 Playwright 的 page 对象（当前标签页）绑定到类中
        """
        self.page = page

    def visit(self, url: str):
        """自动打开指定的网址"""
        # wait_until="domcontentloaded" 意思是只要网页骨架加载好就立刻执行下一步，不卡死在网络图片加载上
        self.page.goto(url, wait_until="domcontentloaded")

    def click(self, selector: str):
        """自动点击某个元素（按钮、链接等）"""
        # 显式等待：确保这个元素在网页上加载出来、可见了，再去点击，防止报错
        self.page.wait_for_selector(selector, state="visible")
        self.page.click(selector)

    def input_text(self, selector: str, text: str):
        """自动在输入框中填入文本"""
        self.page.wait_for_selector(selector, state="visible")
        # fill 会自动先清空输入框原本的内容，再填入新文本
        self.page.fill(selector, text)

    def get_text(self, selector: str) -> str:
        """获取某个标签的文本内容（通常用于断言报错提示是否正确）"""
        self.page.wait_for_selector(selector, state="visible")
        return self.page.inner_text(selector)