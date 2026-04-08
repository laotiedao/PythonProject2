from pages.page_back_login import BackLogin
from pages.page_loan_manager import LoanManager
from scripts import logger
from tools import DriverTools


class TestLoanManager(object):

    def setup_method(self):
        # 获取driver
        dr = DriverTools.get_driver()
        # 创建页面对象
        self.loan_page = LoanManager(dr)
        # 获取后台登录页面
        self.login = BackLogin(dr)
        self.login.open_back_url()  # 打开后台登录页面
        # 调用登录方法登录成功
        self.login.back_login("admin","HM_2025_test","8888")

    def teardown_method(self):
        DriverTools.quit_driver()

    def test_01_loan_manager_pass(self):
        """额度审核通过"""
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