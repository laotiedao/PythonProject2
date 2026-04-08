from selenium.webdriver.common.by import By
from base.page_base import BasePage
from config import BACK_URL


class BackLogin(BasePage):
    """后台登录页面"""

    # 后台登录
    __back_url = BACK_URL
    # 定位元素
    __username = (By.ID, "username")
    __password = (By.ID, "password")
    __img_code = (By.ID, "valicode")
    __login_btn = (By.CLASS_NAME, "login-button")
    # 获取结果元素
    __result = (By.XPATH, "//div[text()='欢迎光临,']")

    def open_back_url(self):
        """打开后台登录页面"""
        self.driver.get(self.__back_url)

    def input_username(self, username):
        """
        输入用户名
        :param username: 用户名数据
        :return: 无
        """
        self.base_input(self.__username, username)

    def input_password(self, password):
        """输入密码"""
        self.base_input(self.__password, password)

    def input_img_code(self, img_code="8888"):
        """输入验证码"""
        self.base_input(self.__img_code, img_code)

    def click_login_btn(self):
        """点击登录按钮"""
        self.base_click(self.__login_btn)

    def get_result_text(self):
        """获取登录结果"""
        return self.fd_element(self.__result).text

    def back_login(self, username, password, img_code="8888"):
        """
        后台登录业务方法
        :param username: 用户名
        :param password: 密码
        :param img_code: 验证码
        :return: 无
        """
        self.input_username(username)
        self.input_password(password)
        self.input_img_code(img_code)
        self.click_login_btn()

