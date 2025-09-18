#此处的t是一个生成器对象
t=(i for i in range(1,4))
print(t)
#此处的t是转换后的元组类型
# t=tuple(t)
# print(t)
print(t.__iter__())
print(t.__next__())
print(t.__next__())
print(t.__next__())

t=tuple(t)
print(t)


#元组是不可变的序列
