from pages.page_register_ex import Register
from scripts import logger
from tools import DriverTools


class TestRegister:
    """测试类：注册页"""

    def test_01_register_success(self, web_driver):
        try:
            # 创建注册页面对象
            self.reg = Register(web_driver)
            # 注册调用
            self.reg.open_url()
            self.reg.register("18800002015", "Aa123456", "8888", "666666")
            # 记录日志
            result = self.reg.get_result_success_text()
            # print(f"注册结果：{result}")
            logger.info(f"注册结果：{result}")
            # 断言结果
            assert "注册成功" in result
            # 截图
            self.reg.get_shot("reg_success.png")
        except Exception as e:
            logger.info(f"注册失败：{e}")
            # 抛出异常
            raise e
