import requests
from jsonpath import jsonpath
'''
将断言内容抽离，接口函数逐渐的模板化
'''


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
# 获取响应数据的表达式
get_value_expr = '$.data.list[0].price'


def goods_search(method, url, headers, body, assert_code, assert_expr, assert_value, get_value_expr):

    # 发送请求 & 接收响应
    res = requests.request(method=method, url=url, headers=headers, params=body)

    # 断言响应码
    assert res.status_code == assert_code

    # 断言数据
    assert jsonpath(res.json(), assert_expr)[0] == assert_value

    # 数据库校验

    # 获取响应参数
    goods_price = jsonpath(res.json(), get_value_expr)[0]
    return goods_price


goods_price = goods_search(api_method, api_url, api_headers, api_body, expected_code, assert_jp_expr, expected_value, get_value_expr)
print(goods_price)