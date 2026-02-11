import requests
'''
将接口定义的四大金刚，与接口函数，完全的隔离开
目的是为了方便做数据管理，和数据维护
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

def goods_search(method, url, headers, body):

    # 发送请求 & 接收响应
    res = requests.request(method=method, url=url, headers=headers, params=body)

    # 断言响应码
    assert res.status_code == 200

    # 断言数据
    assert res.json()['data']['list'][0]['id'] == 2307

    # 数据库校验

    # 获取响应参数
    goods_price = res.json()['data']['list'][0]['price']
    return goods_price


goods_price = goods_search(api_method, api_url, api_headers, api_body)
print(goods_price)