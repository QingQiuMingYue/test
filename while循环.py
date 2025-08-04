a=1
sum=0
while a<101:
    sum += a
    a+=1
print(sum)
'''
题目：数字累加器
要求：
编写一个程序，让用户输入一个正整数 n，然后使用 while 循环计算 1 到 n 的所有整数之和，并输出结果。

进阶要求：

如果用户输入的不是正整数，提示错误并要求重新输入。
累加过程中显示当前累加的数字和中间结果（可选）。
'''
a=1
p=input("请输入正整数")
pp=int(p)
sum1=0
while a<=pp:
    sum1+=a
    a+=1
print(sum1)

a=1
p=input("请输入正整数：")
pp=int(p)
if p > 0:
    sum1 = 0
    while a <= pp:
        sum1 += a
        a += 1
    print(sum1)
else:
    print("不允许作弊")