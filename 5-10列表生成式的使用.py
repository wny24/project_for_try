import random
#引入随机数对象
lst=[item for item in range(1,11)]
print(lst)

lst=[item*item for item in range(1,11)]
print(lst)

lst=[random.randint(1,100) for _ in range(10)]
print(lst)

lst=[i for i in range(1,11) if i%2==0]

print(lst)

#这是一个测试用的annotation
