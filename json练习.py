import json

data={
    "name":"张三",
    "age":"30",
    "isStudent":False,
    "address":{
        "city":'Beijing',
        "street":'科技东路'
    }

}

with open('user_info.json','w',encoding='utf-8') as file:
    json.dump(data,file,ensure_ascii=False)


