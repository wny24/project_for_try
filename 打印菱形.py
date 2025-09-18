row=eval(input('请输入菱形的行数：'))
if row%2==0:
    print('请输入奇数行')
    pass
for i in range(1,row//2+2):
    for j in range(1,4-i+1):
        print(' ',end='')
    for k in range(1,2*i-1+1):
        print('*',end='')
    print()

for i in range(1,row//2+1):
    for j in range(1,i+1):
        print(' ',end='')
    for k in range(1,2*(4-i)-1+1):
        print('*',end='')
    print()

