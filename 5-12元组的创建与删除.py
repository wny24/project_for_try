t=('hello',[10,20,30],'python','world')
print(t)

t=tuple('helloworld')
print(t)

t=tuple([10,20,30])
print(t)

#序列的操作
print('10在元组中是否存在',(10 in t))
print('10在元组中是否不存在',(10 not in t))
print('最大值',max(t))
print('最小值',min(t))
print('len',len(t))
print(t.index(10))
print(t.count(10))

#如果元组只有一个元素
t=(10)
print(t,type(10))

#如果元组只有一个元素，逗号不能省
t=(10,)
print(t,type(t))
