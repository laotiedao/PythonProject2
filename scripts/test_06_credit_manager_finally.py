from pages.page_loan_manager import LoanManager
from scripts import logger


class TestLoanManager(object):

    def test_01_loan_manager_pass(self, web_driver,b_login):
        """额度审核通过"""
        try:
            # 创建页面对象
            self.loan_page = LoanManager(web_driver)
            # 调用方法
            self.loan_page.credit_application_review("18800002008")
            # 记录日志结果
            self.loan_page.click_app_rec("18800002008")
            result = self.loan_page.get_result_text()
            logger.info(f"额度审核结果：{result}")
            # 断言
            assert "通过" == result
            # 截图
            self.loan_page.get_shot("loan_pass.png")
        except Exception as e:
            logger.error(f"额度审核失败：{e}")
            raise
