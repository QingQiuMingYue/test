"""
python语言中有三种基本结构:
1.顺序结构
2.选择结构/分支结构/判断结构
根据选择条件进行判断,然后根据判断结果选择要执行的程序语句,会改变程序的执行流程
if单分支选择语句:
    if 布尔表达式:
        条件成立执行语句;
    1.if之后跟布尔表达式
    2.布尔表达式后用:
    3.if的执行语句 必须要缩进

    if else双分支选择结构:
    if 布尔表达式:
        条件成立执行语句
    else:
        条件不成立执行语句;
    1.if后跟布尔表达式
    2.布尔表达式后使用:
    3.else后跟:
    4.if和else执行语句都要缩进
    5.如果没有执行语句,可以使用pass占位

    if else语句,要么执行if语句,要么执行else语句,if和else不会同时被执行

    如果有多个条件需要判断,使用if else嵌套语句比较麻烦
    此时可以使用多分支选择语句
    if elif else语句
    if 布尔表达式:
        条件成立执行语句;
    elif 布尔表达式2:
        条件成立执行语句;
    elif 布尔表达式3:
        条件成立执行语句;
    elif...
    elif 布尔表达式n:
        条件成立执行语句;
    else:
        以上条件都不成立 执行语句;

"""
a=10;
b=20;
#if判断判断语句
if a>b:
    print(a);

#if else语句
if a>b:
    print("%s是最大值"%(a));#%s格式化为字符串
else:
    print("%s是最大值"%(b));

#pass占位
if a>b:
    pass#占位,如果没有执行语句,可以使用pass占位
else:
    print("else执行语句");

"""
工资收入定段位:
工资12000以上:输出土豪
工资8-12000:输出小康
工资5-8000:输出白领
工资3-5000:输出蓝领
工资0-3000:输出屌丝

if和else是可以嵌套:
    if 布尔表达式:
        条件成立执行语句;
    else:
        if条件表达式:
            条件成立执行语句;
        else:
            条件不成立执行语句;

input():从键盘输入,读取一个字符串


salary=input("请输入你的工资:");
money=int(salary);#把输入工资转换为int类型
if money>=12000:
    print("土豪");
else:
    if money>=8000 and money<12000:
        print("小康");
    else:
        if money>=5000 and money<8000:
            print("白领");
        else:
            if money>=3000 and money<5000:
                print("蓝领");
            else:
                if money>=0 and money<3000:
                    print("屌丝");
                else:
                    print("你的工资错误!");

"""

salary=input("请输入你的工资:");
money=int(salary);#把输入工资转换为int类型
if money>=12000:
    print("土豪");
elif money>=8000 and money<12000:
    print("小康");
elif money>=5000 and money<8000:
    print("白领");
elif money>=3000 and money<5000:
    print("蓝领");
elif money>=0 and money<3000:
    print("屌丝");
else:
    print("你输入的工资不正确");

