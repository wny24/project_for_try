d={'hello':10,'world':20,'python':30}
#访问字典中的元素
#(1)使用d[key]
print(d['hello'])
#(2)d.get(key)
print(d.get('hello'))

#d.get()方法可以指定默认值
print(d.get('java'))
print(d.get('java','不存在'))

#字典的遍历
for item in d.items():
    print(item)

for key,value in d.items():
    print(key,'-->',value)