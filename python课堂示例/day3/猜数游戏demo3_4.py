import random
"""
猜测电脑随机产生的数字,五次猜测机会,猜测大了,会提示猜大了
猜测小了,会提示猜测小了

"""
#随机产生1-100之间的随机数
computer=random.randint(1,100);
a=1;
while a<=5:

    person=int(input("猜数游戏:你已经进入第%d次猜测,请输入1-100之间的数字,还剩余%d次机会"%(a,5-a)));
    #判断
    if person>computer:
        print("笨蛋你猜大了");
    elif person<computer:
        print("菜鸟你猜小了");
    else:
        print("恭喜你猜对了");
    a+=1;

print("电脑随机产生的数字是:%d"%computer);