import random;
"""
剪刀石头布游戏:
1.电脑产生随机数1-3
2.声明一个变量,用来标记电脑产生随机数对应的值

3.从控制台输入你的数字
4.声明一个变量,用来标记从键盘读取的数字对应的值

"""
#电脑产生随机数1-3
cpt=random.randint(1,3);
s="出拳";
if cpt==1:
    s="剪刀";
elif cpt==2:
    s="石头";
elif cpt==3:
    s="布";
#从键盘读取数据
p=input("剪刀石头布游戏:1.剪刀 2.石头 3.布");
#声明一个变量 标记
per="出拳";
if p=="1":
    per="剪刀";
elif p=="2":
    per="石头";
elif p=="3":
    per="布";
else:
    per="小样,想作弊是吧?";

#pk
if((cpt==1 and p=="1") or (cpt==2 and p=="2") or (cpt==3 and p=="3")):
    print("你出拳是:%s,电脑出拳是:%s,我类个去平局!!!"%(per,s));
elif(cpt==1 and p=="3" or cpt==2 and p=="1" or cpt==3 and p=="2"):
    print("你出拳是:%s,电脑出拳是:%s,电脑赢了!!!" % (per, s));
elif(cpt==1 and p=="2" or cpt==2 and p=="3" or cpt==3 and p=="1"):
    print("你出拳是:%s,电脑出拳是:%s,恭喜你赢了!!!" % (per, s));
else:
    print(per);
