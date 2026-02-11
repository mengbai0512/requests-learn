# pymysql 是python中专门用来连接mysql数据库
# 下载：pip install pymysql
import pymysql
from pymysql.cursors import DictCursor


# 在连接数据库之前，首先要明确配置项，这个配置项是以字典形式存在的
# 设置连接配置
dyc_db_config = {
    'host': '47.103.126.208',  # 数据库所在服务器ip
    'port': 3306,  # 数据库端口号
    'user': 'deyunce',  # 数据库账号
    'password': '123456',  # 数据库密码
    'database': 'mall',  # 数据库名称
    'cursorclass': DictCursor  # 指定查询后返回的结果为字典
}
# 创建数据库连接
dyc_db = pymysql.connect(**dyc_db_config)
# 创建游标   数据库内所有的操作，都是基于这个游标来完成的
dyc_db_cursor = dyc_db.cursor()
# 预置sql语句
sql = 'select * from ls_goods where name like "%德云测秒杀商品%"'
# 通过游标来执行sql
dyc_db_cursor.execute(sql)
# 通过游标获取执行结果
# print(dyc_db_cursor.fetchall())  # fetchall  获取所有查询结果
print(dyc_db_cursor.fetchone())  # fetchone  获取第一行数据
# print(dyc_db_cursor.fetchone())  # fetchone  获取第一行数据
