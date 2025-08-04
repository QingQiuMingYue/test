"""
python语言中声明变量的语法:
变量名=初始值;
变量在程序运行过程中,如果值发生了变量,后边再使用这个变量时,
使用的是变量发生变化后的值

"""
a=10;#赋值
print(a);
b=c=10;#链式赋值
print(b);
print(c);
x,y=12,14;#交叉赋值
print(x);
print(y);
print("********");
a=a+b;
print(a);#20
a=a-b;
print(a);#10
x2=14;#type函数可以查看变量的数据类型
print(x2);
print(type(x2));
x2="abc";
print(x2);
print(type(x2));

"""
python语言中数据类型:
1.数字型
	int整数型
	float浮点型

2.字符串 str 可以存储汉字,数字,以及字母
使用双音号或者单引号引起来

3.bool型 布尔型 值True或者False

4.None,如果在声明变量时,值不能确定,可以先把变量声明None类型
"""
#声明整数型
x3=12;
print(type(x3));
x4=12.345;#float型
print(type(x4));
#字符串类型
s="python你好";
print(s);
print(type(s));
s2='hello python';
print(s2);
print(type(s2));
#布尔型
bo=True;
print(bo);
print(type(bo));
bo2=False;
print(bo2);
print(type(bo2));
#None类型
mm=None;
print(mm);


















