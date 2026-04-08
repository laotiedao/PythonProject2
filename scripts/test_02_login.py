from pages.page_login import Login
from scripts import logger
from tools import DriverTools


class TestLogin(object):

    def setup_method(self):
        # 获取driver
        dr = DriverTools.get_driver()
        # 创建页面对象
        self.login_page = Login(dr)
        # 打开网页
        self.login_page.open_url()

    def teardown_method(self):
        DriverTools.quit_driver()

    def test_01_login_success(self):
        """登录成功"""
        # 调用登录方法
        self.login_page.login("18800002001", "Aa123456")
        # 记录日志
        result = self.login_page.get_result_success_text()
        logger.info(f"登录结果：{result}")
        # 断言
        assert "18800002001" == result
        # 截图
        self.login_page.get_shot("login_success.png")


    def test_02_login_fail_phone_not_exist(self):
        """登录失败：手机号已存在"""
        self.login_page.login("19900002002", "Aa123456")
        result = self.login_page.get_result_fail_text()
        logger.info(f"登录结果：{result}")
        assert "用户不存在" == result
        self.login_page.get_shot("login_fail_phone_not_exist.png")

    def test_03_login_fail_pwd_error(self):
        """登录失败：密码错误"""
        self.login_page.login("18800002001", "aa1234567")
        result = self.login_page.get_result_fail_text()
        logger.info(f"登录结果：{result}")
        assert "密码错误" in result
        self.login_page.get_shot("login_fail_pwd_error.png")

    def test_04_login_fail_pwd_is_none(self):
        """登录失败：密码为空"""
        self.login_page.login("18800002001", "")
        result = self.login_page.get_result_fail_text()
        logger.info(f"登录结果：{result}")
        assert "密码不能为空" in self.login_page.get_result_fail_text()
        self.login_page.get_shot("login_fail_pwd_is_none.png")