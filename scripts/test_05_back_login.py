from pages.page_back_login import BackLogin
from scripts import logger
from tools import DriverTools


class TestBackLogin(object):

    def setup_method(self):
        # 获取driver
        dr = DriverTools.get_driver()
        # 创建页面对象
        self.back_login_page = BackLogin(dr)
        # 获取后台登录页面
        self.back_login_page.open_back_url()

    def teardown_method(self):
        DriverTools.quit_driver()

    def test_01_back_login_success(self):
        """后台登录成功"""
        # 调用登录方法
        self.back_login_page.back_login("admin", "HM_2025_test", "8888")
        # 记录日志结果
        result = self.back_login_page.get_result_text()
        logger.info(f"后台登录结果：{result}")
        # 断言
        assert "欢迎光临" in result
        # 截图
        self.back_login_page.get_shot("back_login_success.png")
