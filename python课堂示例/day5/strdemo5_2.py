"""
切片:[起始位置:终止位置:步长];
str切片:起始位置如果不写,默认从0开始
终止位置如果不写,默认到末尾结束
步长如果不写,默认为1

"""
import random;
stuname="我们要好好学习python";
a=stuname[::];
print(a);
#起始位置是可以取到的,但是终止位置是取不到的
b=stuname[2:4:1];
print(b);
c=stuname[:2:];
print(c);
d=stuname[::-1];
print(d);
f=stuname[5:2:-1];
print(f);
p=stuname[::-2];
print(p);
#去掉空格
hobby="抽烟     喝酒      烫头发";
listname=hobby.split(" ");
strn=""
#遍历列表
for x in listname:
    strn=strn+x;
print(strn);
"""
strm="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890";
#定义一个空字符串
yyt="";
for y in range(0,4,1):
    #随机字符串中产生一个索引
    i=random.randint(0,len(strm)-1);
    yyt+=strm[i];

print("验证码:"+yyt);
per=input("请输入验证码:");
#把验证码统一转换为大写
mm=yyt.upper();
nn=per.upper();
if mm==nn:
    print("验证码正确");
else:
    print("验证码错误");
"""

"""
敏感词过滤:
strm="你坏,我坏,你好坏啊!";
smt=strm.replace("坏","*");
print(smt);

listname=["台独","国民党","枪","暴力","坏"]
"""
mmt=input("请输入聊天内容:")
listname=["台独","国民党","枪","暴力","坏"];
#遍历列表
for x in listname:
    mmt=mmt.replace(x,"*"*len(x));
print(mmt);




