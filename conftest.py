# 存放前后置函数
import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from pages.page_login import Login
from pages.page_back_login import BackLogin
from config import *


@pytest.fixture
def web_driver():
    """Chrome浏览器"""
    # 前置:创建浏览器驱动对象
    chrome_options = Options()
    chrome_options.binary_location = r"D:\123pan\chrome-win64\chrome.exe"  # 指定Chrome浏览器路径
    
    path = r"D:\BaoMiaoDownloads\anaconda3\Scripts\chromedriver.exe"  # 定义驱动路径
    ser = Service(executable_path=path)  # 实例化Chrome浏览器服务驱动
    driver = webdriver.Chrome(service=ser, options=chrome_options)  # 打开Chrome浏览器
    # 设置浏览器最大化
    driver.maximize_window()
    driver.implicitly_wait(10)
    # 返回浏览器驱动对象
    yield driver
    # 后置：退出浏览器驱动对象
    time.sleep(2)
    driver.quit()


@pytest.fixture
def a_login(web_driver, phone=USER, pwd=PWD):
    """前台登录功能"""
    login_page = Login(web_driver)  # 创建登录页面类对象
    login_page.open_url()  # 打开登录页面
    login_page.login(phone, pwd)  # 登录


@pytest.fixture
def b_login(web_driver, username=USERNAME, password=PASSWORD, img_code=IMG_CODE):
    """后台登录功能"""
    # 创建登录页面类对象
    login_page = BackLogin(web_driver)
    # 打开后台登录页面
    login_page.open_back_url()
    # 登录后台
    login_page.back_login(username, password, img_code)
