from config import *
from pages.page_back_login import BackLogin
from pages.page_credit_application import CreditApplication
from pages.page_loan_manager import LoanManager
from pages.page_login import Login
from scripts import logger


class TestBusiness(object):
    """核心业务测试"""

    def test_00_business_success(self, web_driver):
        """核心业务1：额度申请审核业务"""
        try:
            # 1.前台登录
            login_page = Login(web_driver)  # 创建页面对象
            login_page.open_url()
            login_page.login(USER, PWD)
            # 2.额度申请
            credit_page = CreditApplication(web_driver)
            credit_page.credit_application("100000", "额度申请详情信息", "8888")
            # 3.后台登录
            back_page = BackLogin(web_driver)  # 创建页面对象
            back_page.open_back_url()
            back_page.back_login(USERNAME, PASSWORD, IMG_CODE)
            # 4.额度审核
            loan_page = LoanManager(web_driver)  # 创建页面对象
            loan_page.credit_application_review(USER)
            # 获取结果+断言
            loan_page.click_app_rec(USER)
            result = loan_page.get_result_text()
            logger.info("额度审核结果：{}".format(result))
            assert "通过" == result
            # 截图
            loan_page.get_shot("business_success.png")
        except Exception as e:
            logger.error("业务执行失败：{}".format(e))
            raise e
