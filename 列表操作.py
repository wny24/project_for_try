#列表是序列的一种
#列表的创建

lst=['hello','world',98,100.5]
print(lst)

lst2=list('helloworld')
print(lst2)

lst3=list(range(1,10,2))
print(lst3)

#列表的一般操作
print(lst+lst3+lst2)
print(lst*3)
print(len(lst))
#print(max(lst))
#print(min(lst))

print(lst2.count('o'))
print(lst2.index('o'))

del lst2

#列表的遍历
#使用for循环遍历列表
for item in lst:
    print(item)

#使用for循环，根据列表的索引进行遍历
for i in range(0,len(lst)):
    print(lst[i])

#enumerate函数 遍历列表
for index,item in enumerate(lst,start=1):
    print(index,item)

#列表的特殊操作




