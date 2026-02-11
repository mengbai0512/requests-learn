# requests是python的一个三方库，
# 是专门用来做接口处理的，底层实际是依赖另一个三方库urllib3
# 下载：
# 设置国内源：pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
# pip install requests  下载完成后会把urllib3的2.0以上版本同步下载，需要降级处理
# 卸载urllib3：pip uninstall urllib3
# 下载指定版本的urllib3：pip install urllib3==1.26


# 发起get请求
# requests.get(url=路径, headers=请求头, params=请求参数)      最终返回的是一个响应体对象
# url参数：包含协议、域名（ip:port）、路径
# headers参数：请求头，必须是字典类型
# params参数：只要是get请求，就一定要使用params，必须是字典类型
# 除非没有任何的参数，不然就用params
# 以下为get请求实例，德云测商城H5端商品搜索接口
# import requests
# url = 'https://mall.deyunce.com/api/goods/getGoodsList'
# headers = {
#     "authorization": "Basic ZGV5dW5jZTo4MjgxMjM=",
#     "content-type": "application/json"
# }
# body = {
#     'page_no': 1,
#     'keyword': '66期专用商品'
# }
# res = requests.get(url=url, headers=headers, params=body)
# print(res)


# 发起post请求，json类型
# requests.post(url=路径, headers=请求头, json=请求参数)      最终返回的是一个响应体对象
# 以下为post请求实例，德云测商城H5端注册接口（json格式）
# import requests
# url = 'https://mall.deyunce.com/api/account/register'
# headers = {
#     "authorization": "Basic ZGV5dW5jZTo4MjgxMjM=",
#     "content-type": "application/json"
# }
# body = {"mobile": "13607051355","password": "a123456","client": 6}
# res = requests.post(url=url, headers=headers, json=body)
# print(res)
# print(res.json())


# 发起post请求，表单类型
# requests.post(url=路径, headers=请求头, data=请求参数)      最终返回的是一个响应体对象
# 以下为post请求实例，ApiFox官方实例接口（表单格式）
# import requests
# url = 'https://petstore-demo.apifox.com/pet'
# body = {'name': 'Hello Kitty', 'status': 'sold'}
# headers = {
#     'content-type': 'x-www-form-urlencode'
# }
# res = requests.post(url=url, headers=headers, data=body)
# print(res)
# print(res.json())


# 发起通用请求请求
# requests.request(method=请求方式, url=路径, headers=请求头, params/json/data根据请求类型和媒体类型选择)      最终返回的是一个响应体对象
# 以下为通用请求实例，德云测商城H5端登录接口
import requests

method = 'post'
url = 'https://mall.deyunce.com/api/account/login'
headers = {
    "authorization": "Basic ZGV5dW5jZTo4MjgxMjM=",
    # "content-type": "application/json"  # 可以省略不填，因为会自动反推
}
body = {"account": "13681959066", "password": "a123456", "client": 6}

res = requests.request(method=method, url=url, headers=headers, json=body)
print(res)
# res.json()    获取响应的获取响应的json数据，python会将json自动转换成字典
print(res.json())
print(type(res.json()))

# res.text      获取响应数据的字符串形式文本
print(res.text)
print(type(res.text))

# res.statu_code   获取响应码
print(res.status_code)
