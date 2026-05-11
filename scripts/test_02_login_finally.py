import pytest
from pages.page_login import Login
from scripts import logger
from tools import DriverTools, read_json


class TestLogin(object):

    arg_names = "username,pwd,expect,img"

    @pytest.mark.parametrize(arg_names, read_json("login_data.json"))
    def test_00_login(self, username, pwd, expect, img,web_driver):
        """登录"""
        try:
            #创建登录页面对象
            self.login_page = Login(web_driver)
            # 调用登录方法
            self.login_page.open_url()
            self.login_page.login(username, pwd)
            # 判断登录结果
            if username == expect:  # 登录成功
                result = self.login_page.get_result_success_text()
            else:  # 登录失败
                result = self.login_page.get_result_fail_text()
            # 记录日志
            logger.info(f"登录结果：{result}")
            # 断言
            assert expect in result
            # 截图
            self.login_page.get_shot(img)
        except Exception as e:
            logger.info(f"用例执行异常：{e}")
            raise
