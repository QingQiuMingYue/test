"""
int float str bool None类型之间相互转换
1.float、str、bool、None转换为int类型,int()
float类型转换为int类型,不是四舍五入,而是直接舍去小数点,相当于向下取整
str类型转换为int类型,字符串必须是整数字符串
bool类型转换为int类型,True是1,False是0
None类型不能转换为int类型
2.int、str、bool、None转换为float类型 float()
把int类型转换为float类型,值默认加个小数点
把str类型转换为float类型,字符串必须是数字字符串
把bool类型转换为float类型,True是1.0,False是0.0
None类型不能转换为float类型
3.int、float、bool、None转换为str类型,str()
int、float、bool、None都可以转换为str类型
4.int、float、str、None类型转换为bool类型 bool()
int类型转换为bool类型,0是False,非0是True
float类型转换为bool类型,0.0是False,非0.0是True
str类型转换为bool类型,""是False,非""是True
None类型转换为bool类型是False
5.int、float、str、bool都不能转换为None类型

"""
#把float类型转换为int类型
a=12.567;
print(a);
print(int(a));
#把str转换为int类型
b="123";
print(int(b));
#把bool类型转换为int类型
c=True;
print(int(c));
d=False;
print(int(d));
print("*********");
#把int类型转换为float类型
x=12;
print(float(x));
#把str类型转换为float类型
x2="123.123";
print(float(x2));
#把bool型转换为float
print(float(True));
print(float(False));
print("*********");
#把int类型转换为str类型
print(str(12));
#把float类型转换为str类型
print(str(12.34));
#把bool类型转换为str类型
print(str(True));
print(str(False));
print(str(None));
print("*********");
#把int类型转换为bool类型
print(bool(0));
#把float类型转换为bool类型
print(bool(0.1));
#把str类型转换为bool类型
print(bool("abc"));
print(bool(None));






























