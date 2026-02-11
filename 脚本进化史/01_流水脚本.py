'''
● 接口定义
  ○ 接口路径
  ○ 请求方式
  ○ 请求头
  ○ 请求体（请求数据）
● 发起请求
● 接收响应
● 响应断言
● 数据库校验
● 数据提取（用来做数据传递）
'''
import requests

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
if res.status_code == 200:
    print('响应码正确！')
else:
    print('响应码错误')

# 断言数据
if res.json()['data']['list'][0]['id'] == 2307:
    print('商品数据正确校验通过')
else:
    print('商品数据有误')


# 数据库校验

# 获取响应参数
goods_price = res.json()['data']['list'][0]['price']
print(goods_price)