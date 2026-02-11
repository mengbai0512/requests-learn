# jsonpath 是专门用来给json数据，通过路径的方式提取json节点的一种表达式
# 下载：pip install jsonpath

from jsonpath import jsonpath

dic = {
    "code": 1,
    "msg": "获取成功",
    "data": {
        "list": [
            {
                "id": 2307,
                "name": "66期专用商品",
                "image": "https:\/\/mall.deyunce.com\/uploads\/images\/20250624134238160743203.jpg",
                "price": "1.00",
                "market_price": "0.00",
                "sales_sum": 0,
                "sort": 0
            }
        ],
        "page_no": 1,
        "page_size": 15,
        "count": 1,
        "more": 0
    },
    "show": 0,
    "time": "0.049459"
}

# jsonpath(字典数据, jsonpath表达式)
# 字典数据，可以使用res.json()
# jsonpath表达式，需要掌握口诀
res = jsonpath(dic, '$.data.list[0].id')[0]  # jsonpath 取值后会返回一个列表

print(res)