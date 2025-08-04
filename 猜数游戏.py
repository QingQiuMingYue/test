import random

computer = random.randint(1, 100)
a = 1
while a <= 5:
    person = int(input("猜数游戏:你已经进入第%d次猜测,请输入1-100之间的数字,还剩余%d次机会：" % (a, 5 - a)));
    if person == computer:
        print("恭喜你猜对了")
        break
    elif person > computer:
        print("猜大了")
    else:
        print("猜小了")
    a = a + 1
print("正确答案是%d，游戏结束"%computer)