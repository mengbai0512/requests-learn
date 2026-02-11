import requests


def goods_search():
    # 接口定义
    url = 'https://mall.deyunce.com/api/goods/getGoodsList'
    method = 'get'
    headers = {
        "authorization": "Basic ZGV5dW5jZTo4MjgxMjM="
    }
    body = {
        "page_no": 1,
        "keyword": "66期专用商品"
    }


    # 发送请求 & 接收响应
    res = requests.request(method=method, url=url, headers=headers, params=body)

    # 断言响应码
    # assert 是python的内置关键字，是专门用来做断言的，等号左边是实际的结果，等号右边预期结果
    assert res.status_code == 200

    # 断言数据
    assert res.json()['data']['list'][0]['id'] == 2307

    # 数据库校验

    # 获取响应参数
    goods_price = res.json()['data']['list'][0]['price']
    return goods_price


goods_price = goods_search()
print(goods_price)