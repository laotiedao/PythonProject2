**项目核心框架介绍**
0.技术构成：python+selenium+PO+pytest+allure+jenkins
1.提供基础框架封装：base层，主要是页面元素定位、页面操作方法封装（公共方法封装）
2.提供页面对象封装：pages层，页面对象封装，主要封装当前页面操作方法（继承base层类）
3.提供页面脚本层：scripts层，主要封装测试的页面业务脚本（基于pytest框架）
4.其他层：data测试数据层（json文件）、report测试报告层（allure）、
log日志层、img图片存储层、config.py是项目配置信息、pytest.ini是pytest配置文件
5.tools工具层（公共工具封装），封装浏览器驱动、操作日志记录、读取JSON文件等