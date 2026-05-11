from conftest import web_driver
from pages.page_open_account import OpenAccount
from scripts import logger


class TestOpenAccount(object):

    def test_01_open_account_success(self,a_login,web_driver):
        """开通资金托管测试"""
        try:
            # 创建页面类对象
            self.account_page = OpenAccount(web_driver())
            # 调用方法
            self.account_page.open_account()
            # 记录结果日志
            result = self.account_page.get_result_text()
            logger.info("开通托管资金的结果：{}".format(result))
            # 断言
            assert "OK" in result
            # 截图
            self.account_page.get_shot("open_account_success.png")
        except Exception as e:
            logger.info("测试用例执行失败：{}".format(e))
            raise
