"""
函数function/方法method

函数包括那些内容:
1.声明函数的关键字
2.函数名
3.参数:参数类型,参数的个数,参数名
参数类型:可以是任意类型
参数个数:任意个,如果有多个参数的时候,参数与参数之间使用逗号分割
由于python是弱类型,所以此时不需要指定参数类型
4.函数的功能/作用
5.返回值,就是你调用函数返回的结果,结果可以任意类型

python语言声明参数的语法:
def 函数名([参数列表]):
    函数体;
    [return 返回值];
在python语言中,函数如果没有返回值语句,默认返回None

函数的分类:
1.没有返回值,没有参数的函数
2.没有返回值,有参数的函数
3.有返回值,没有参数的函数
4.有返回值,有参数的函数


"""
#没有返回值 没有参数的函数
def methoda():
    print("methoda函数");

#调用函数
methoda();
a=methoda();
print(a);

#没有返回值,有参数的函数
def methodb(x,y):#形式参数简称形参
    print("methodb函数");
    print(x+y);
    print("x=%d"%x);
    print("y=%d"%y);

methodb(10,20);#10,20实际参数简称实参
#相当于交叉赋值
a1,b1=10,20;

#没有参数 有返回值的函数
def methodc():
    print("method函数执行");
    return 1+2;#表示返回值,返回值的类型,可以是任意类型,可以是具体数值,也可以是表达式

t=methodc();#函数的返回值,就是返回在调用函数处
print(t);
print("*************");
"""
return可以用在方法中,作为返回值语句
return可以用循环中,作为流程控制语句

流程控制语句
1.break 用在循环中,条件成立,跳出当前循环(一层)
2.continue 用在循环中,条件成立,结束当次循环
3.return 用在循环中,条件成立,跳出循环,并且结束当前函数

"""
def returnmothod():
    for u in range(0,10,1):
        if u==5:
            return ;
        print("循环执行次数:%d" % u);

    print("returnmethod函数");

returnmothod();

#有返回值 有参数的函数
def methodd(x,y):
    print("methodd函数执行");
    return x+y;

mm=methodd(12,34);
print(mm);













