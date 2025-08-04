"""
for in range循环语法:
for 变量名 in range(起始值,终止值,步长):
    循环执行体;
步长如果不写,默认递增1

a=1;
while a<10:
    print(a);
    a+=1;

for in循环的语法结构:
for 变量名 in 容器名:
    循环体;
for in 主要用来遍历容器
容器:list列表,tuple元组

"""
for a in range(1,10,1):
    print("for循环执行次数:%d"%a);

s="人生苦短,我用python";
#for in循环
for x in s:
    print(x);

for a in range(1,10,1):
    for b in range(1,a+1,1):
        print("%d*%d=%d\t" % (b, a, a * b), end="");
    print();












