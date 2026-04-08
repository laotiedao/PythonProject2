from pages.page_credit_application import CreditApplication
from pages.page_login import Login
from scripts import logger
from tools import DriverTools


class TestCreditApplication(object):

    def setup_method(self):
        dr = DriverTools.get_driver()
        # 登录
        login_page = Login(dr)  # 创建登录页面类对象
        login_page.open_url()  # 打开登录页面
        login_page.login("18800002008", "Aa123456")  # 登录
        # 创建额度申请页面类对象
        self.credit_page = CreditApplication(dr)
    def teardown_method(self):
        DriverTools.quit_driver()

    def test_01_credit_application_success(self):
        """"""
        try:
            # 调用方法
            self.credit_page.credit_application("100000","额度申请详情信息","8888")
            # 记录结果日志
            resutl = self.credit_page.get_result_text()
            logger.info("额度申请结果：{}".format(resutl))
            # 断言
            assert "100,000.00" == resutl
            # 成功截图
            self.credit_page.get_shot("credit_success.png")
        except Exception as e:
            # 失败截图
            self.credit_page.get_shot("credit_fail.png")
            # 记录错误日志
            logger.error("额度申请失败：{}".format(e))
            raise