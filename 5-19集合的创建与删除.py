#{}直接创建集合
s={10,20,30,40}
print(s)
#集合只能存储不可变数据类型
# s={[10,20],[30,40]}

#使用set()创建集合
s=set()
print(s)
s={}
print(s,type(s))

s=set('helloworld')
print(s)

s2=set([10,20,30])
print(s2)

s3=set(range(1,10))
print(s3)

#集合属于序列的一种
print(max(s3))
print(min(s3))
print(len(s3))
