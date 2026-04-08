# 1.导包
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

# 2.打开浏览器（创建浏览器驱动对象）
path = r"C:\Program Files\Python311\chromedriver.exe"
ser = Service(executable_path=path)  # Chrome浏览器驱动服务对象
driver = webdriver.Chrome(service=ser)  # 打开Chrome浏览器
# 3.输入网址
driver.get("http://121.43.169.97:8081/common/member/reg")
# 4.页面操作
driver.find_element(By.ID, "phone").send_keys("18800001009")
driver.find_element(By.ID, "password").send_keys("Aa123456")
driver.find_element(By.ID, "verifycode").send_keys("8888")
driver.find_element(By.ID, "get_phone_code").click()  # 获取手机验证码
time.sleep(2)
driver.find_element(By.ID, "phone_code").send_keys("666666")
driver.find_element(By.CLASS_NAME, "lg-btn").click()
# 5.等待2秒
time.sleep(2)
# 6.退出浏览器
driver.quit()
