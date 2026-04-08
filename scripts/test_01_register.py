from pages.page_register_ex import Register
from scripts import logger
from tools import DriverTools


class TestRegister:
    """测试类：注册页"""

    def setup_method(self):
        """前置：初始化"""
        # 创建浏览器对象
        dr = DriverTools.get_driver()
        # 创建注册页面对象
        self.reg = Register(driver=dr)
        # 调用方法：打开注册页面
        self.reg.open_url()

    def teardown_method(self):
        """后置：关闭浏览器"""
        DriverTools.quit_driver()

    def test_01_register_success(self):
        # 注册调用
        self.reg.register("18800002014", "Aa123456", "8888", "666666")
        # 记录日志
        result = self.reg.get_result_success_text()
        # print(f"注册结果：{result}")
        logger.info(f"注册结果：{result}")
        # 断言结果
        assert "注册成功" in result
        # 截图
        self.reg.get_shot("reg_success.png")

    def test_02_register_fail_phone_exists(self):
        # 注册调用
        self.reg.register("18800002001", "Aa123456", "8888", "666666")
        # 记录日志
        result = self.reg.get_result_fail_text()
        logger.info(f"注册结果：{result}")
        # 断言结果
        assert "注册抢88现金" in result
        # 截图
        self.reg.get_shot("reg_fail.png")
