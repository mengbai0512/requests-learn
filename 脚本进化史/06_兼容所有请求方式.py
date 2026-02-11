import requests
import pymysql
from pymysql.cursors import DictCursor
from jsonpath import jsonpath

'''
将json、data、params，集中在一个函数中
'''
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
# 创建游标
dyc_db_cursor = dyc_db.cursor()



# 接口定义
api_url = 'https://mall.deyunce.com/api/goods/getGoodsList'
api_method = 'get'
api_headers = {
    "authorization": "Basic ZGV5dW5jZTo4MjgxMjM="
}
api_body = {
    "page_no": 1,
    "keyword": "66期专用商品"
}
# 预期响应码
expected_code = 200
# 断言接送数据的表达式
assert_jp_expr = '$.data.list[0].id'
# 预期断言数据
expected_value = 2307
# 预置sql语句
sql = 'select * from ls_goods where name="66期专用商品"'
# 数据库校验字段
sql_content = 'content'
# 数据库校验的值
sql_value = '66期专用'
# 获取响应数据的表达式
get_value_expr = '$.data.list[0].price'


def send_request(method, url, headers, params=None, json=None, data=None, assert_code=200, assert_expr=None, assert_value=None, sql=None, sql_content=None, sql_value=None, get_value_expr=None):

    # 发送请求 & 接收响应
    res = requests.request(method=method, url=url, headers=headers, params=params, json=json, data=data)
    # 断言响应码
    assert res.status_code == assert_code

    # 断言数据
    if assert_expr:
        assert jsonpath(res.json(), assert_expr)[0] == assert_value

    # 数据库校验
    if sql:
        dyc_db_cursor.execute(sql)
        sql_dic = dyc_db_cursor.fetchone()
        assert sql_dic[sql_content] == sql_value
    # 获取响应参数
    if get_value_expr:
        return_value = jsonpath(res.json(), get_value_expr)[0]
        return return_value

    return res


goods_price = send_request(method=api_method, url=api_url, headers=api_headers, params=api_body, assert_code=expected_code, assert_expr=assert_jp_expr, assert_value=expected_value, sql=sql,sql_content=sql_content, sql_value=sql_value, get_value_expr=get_value_expr)
print(goods_price)


url = 'https://mall.deyunce.com/api/account/login'
method = 'post'
headers = {"authorization": "Basic ZGV5dW5jZTo4MjgxMjM="}
body = {"account":"13681959066","password":"a123456","client":6}
get_value_expr = '$.data.token'

res = send_request(url=url, method=method, headers=headers, json=body, get_value_expr=get_value_expr)
print(res)


url = 'https://mall.deyunce.com/api/user/myWallet'
method = 'get'
headers = {"authorization": "Basic ZGV5dW5jZTo4MjgxMjM=", "token": res}
get_value_expr = '$.data.user_money'

money = send_request(method=method, url=url, headers=headers, get_value_expr=get_value_expr)
print(money)

