# faker:模拟测试数据   pip install faker
# 导包
from faker import Faker

# 创建对象
fk = Faker('zh_CN')
# 调用方法
print(fk.name())  # 姓名
print(fk.phone_number())  # 手机号
print(fk.ssn())  # 身份证
print(fk.address())  # 地址
