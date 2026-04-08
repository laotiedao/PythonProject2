from pages.page_login import Login
from pages.page_open_account import OpenAccount
from scripts import logger
from tools import DriverTools


class TestOpenAccount(object):

    def setup_method(self):
        # 前置登录
        dr = DriverTools.get_driver()  # 获取浏览器驱动对象
        login_page = Login(dr)  # 创建登录页面类对象
        login_page.open_url()  # 打开登录页面
        login_page.login("18800002008","Aa123456")  # 登录
        # 创建页面类对象
        self.account_page = OpenAccount(dr)

    def teardown_method(self):
        # 退出浏览器
        DriverTools.quit_driver()

    def test_01_open_account_success(self):
        """开通资金托管测试"""
        # 调用方法
        self.account_page.open_account()
        # 记录结果日志
        result = self.account_page.get_result_text()
        logger.info("开通托管资金的结果：{}".format(result))
        # 断言
        assert "OK" in result
        # 截图
        self.account_page.get_shot("open_account_success.png")