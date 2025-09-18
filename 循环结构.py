'''
i=3
while i>=0:
    account=input('请输入用户名：')
    password=input('请输入密码:')
    if account=='wny' and password=='888888':
        print('系统登录成功，请稍等')
    else:
        print('系统登录失败，您还剩余',i,'次机会')
        i=i-1

print('系统登录机会用完，登录失败')
'''
for i in range(1,6):
    for j in range(1,6-i+1):
        print('*',end='')
    print()

for i in range(1,6):
    for j in range(1,5-i+1):
        print(' ',end='')
    for k in range(1,2*i-1+1):
        print('*',end='')
    print()

for i in range(1,6):
    for j in range(1,i+1):
        print(' ',end='')
    for k in range(1,2*(5-i)-1+1):
        print('*',end='')
    print()