from pages.page_credit_application import CreditApplication
from scripts import logger


class TestCreditApplication(object):

    def test_01_credit_application_success(self, web_driver, a_login):
        """测试额度申请提交成功"""
        try:
            # 创建额度申请页面类对象
            self.credit_page = CreditApplication(web_driver)
            # 调用方法
            self.credit_page.credit_application("100000", "额度申请详情信息", "8888")
            # 记录结果日志
            result = self.credit_page.get_result_text()
            logger.info("额度申请结果：{}".format(result))
            # 断言
            assert "100,000.00" == result
            # 成功截图
            self.credit_page.get_shot("credit_success.png")
        except Exception as e:
            # 失败截图
            self.credit_page.get_shot("credit_fail.png")
            # 记录错误日志
            logger.error("额度申请失败：{}".format(e))
            raise
