# tests/test_login.py
import pytest
import yaml
from pages.login_page import LoginPage

# 1. 编写一个辅助函数，用来读取 YAML 数据文件
def load_test_data():
    with open("data/login_data.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

# 2. 从配置文件中读取网址
with open("config/config.yaml", "r", encoding="utf-8") as f:
    config = yaml.safe_load(f)
    BASE_URL = config["base_url"]


# 3. 使用 Pytest 参数化魔法：数据文件里有几条数据，这个测试用例就会自动跑几次！
@pytest.mark.parametrize("case", load_test_data())
def test_login(browser_page, case):
    """数据驱动测试：一条代码搞定所有登录场景"""
    login_page = LoginPage(browser_page)
    
    # 使用配置文件的网址
    login_page.visit(BASE_URL)
    
    # 动态传入 YAML 里的账号和密码
    login_page.login_with(case["username"], case["password"])
    
    # 4. 根据预期的结果进行动态断言
    if case["expected"] == "success":
        assert "inventory.html" in browser_page.url, "登录成功后未跳转到商品页！"
    else:
        error_text = login_page.get_error_tip()
        assert case["expected"] in error_text, f"实际错误提示为: {error_text}"