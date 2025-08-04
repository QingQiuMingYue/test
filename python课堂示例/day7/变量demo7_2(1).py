"""
self实例变量:
使用对象名.变量名调用
类变量:
在函数外,类体中直接声明的变量
使用对象名.变量名调用
使用类名.变量名调用


"""

class Variable:

    b=30;#类变量
    def __init__(self,a):
        self.a=a;#实例变量

#实例化对象
v=Variable(10);
#使用对象名调用实例变量
print(v.a);
#使用对象调用类变量
print(v.b);
#实例化对象
v2=Variable(20);
#使用对象名调用实例变量
print(v2.a);
#使用对象名调用类变量
print(v2.b);
#使类名调用类变量
print(Variable.b);

print("***********");
v.a=11;
print(v.a);
v2.a=18;
print(v2.a);
Variable.b=55;
print(v.b);
print(v2.b);
print(v)
print(v2)