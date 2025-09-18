s='HelloWorld'
s1=s[0:5:2]
s2=s[0:len(s)]
print(s1)
print(s2)
'''
lst=['hello','world','python','php']

for item in lst:
    print(item)

for i in range(1,len(lst)):
    print(i,'-->',lst[i])

for index,item in enumerate(lst,start=2):
    print(item)
    print(index)


lst.append('sql')
print(lst,id(lst))

lst.remove('python')
print(lst,id(lst))

print(lst[1])
print(lst.pop(1))
print(lst)
'''
lst=[4,5,6,3,89,65,4,51,2]
lst2=sorted(lst)
print(lst)
print(lst2)

