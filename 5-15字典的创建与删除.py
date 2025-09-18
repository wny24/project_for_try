#创建字典
d={10:'cat',20:'dog',30:'pet',40:'zoo'}
print(d)


#zip函数
lst1=[10,20,30,40]
lst2=['cat','dog','pet','zoo','car']
zipobj=zip(lst1,lst2)
print(zipobj)

# print(list(zipobj))

print(dict(zipobj))

#使用参数创建字典
d=dict(cat=10,dog=20)
print(d)

#不可变数据类型（元组）可以作为键
t=(10,20,30)
print({t:10})

#可变数据类型（列表）不可以作为键
# lst=[10,20,30]
# print({lst:10})

#字典属于序列
print(max(d))
print(min(d))
print(len(d))
