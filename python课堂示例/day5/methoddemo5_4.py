"""
变量:
1.全局变量
在函数外声明的变量是全局变量
在函数中 可以使用global关键字声明全局变量
全局变量在整个py文件 都是有效的

2.局部变量
在函数中声明的变量称为局部变量
函数签名时的形式参数也时局部变量
局部变量只能在声明它的函数中使用
局部超出声明它的范围会被自动释放掉

"""
#全局变量
a=10;
def methoda(x,y):#形式参数也是局部变量
    #局部变量
    mm="张三";
    global name;#全局变量
    name="李四";
    print(a);
    print(x);
    print(y);
    print(mm);
    print(name);

print(a);
methoda(12,34);
print(name);


"""
传递参数:
1.可变类型和不可变类型
不可变数据类型:int、float、str、bool、None、tuple
可变数据类型:list、set、dict、object
不可变数据类型传递参数,互不影响
可变类型传递参数:
1.可变类型传递参数,当指向没有发生变化,修改数据,相互影响
2.可变类型传递参数,当指向发生变化时,修改数据,互不影响

2.必选参数传参:实参个数要和形参个数一致
3.默认值传参:调用函数时,如果没有传递参数,那么使用默认值,如果传递参数,就使用传递的参数
4.可变元组传参 *参数名:可以传递多个参数,参数会以元组的形式进行存储
5.可变字典传参 **参数名:传递的参数以字典形式进行存储
6.关键字传参 *,参数名:参数名=值

匿名函数:使用lambda关键字

"""

"""
#不可变类型传递参数
def methody(m):
    print(m);
    m.replace("a","mm");
    print(m);

s="abc"
methody(s);
print(s);
"""
def methodx(a):#a=ls=[12,3,4,5]
    print(a);
    a.append(6);
    print(a);

ls=[12,3,4,5];#可变类型传递参数
methodx(ls);
print(ls);

ls2=[3,4,5];
def methodz(aa):#aa=ls2=[3,4,5]
    aa=[34,5,7];#aa=[34,5,7]
    print(aa);
    aa.append(67);
    print(aa);

methodz(ls2);
print(ls2);

#必选参数
def methodk(t1,t2):
    print(t1);
    print(t2);

methodk(12,3);
#默认值传递参数
def methodw(name="jack"):#默认值参数
    print(name);

methodw("李四");
#可变元组传递参数
def methodr(*tup):#*tup可变元组
    print(tup);
    print(type(tup));

methodr(12,45,67,89,56);
#可变字典传参
def methodyy(**kw):
    print(kw);
    print(type(kw));

methodyy(name="jack",age=20,sex="男");

#关键字传参
def methodp(*,namex):
    print(namex);

methodp(namex="李四");

def methodee(name,age=20,*,sex):
    print(name);
    print(age);
    print(sex);

methodee("rose",30,sex="男");
print("**************")
def methodnn(a,b,*tup):
    print(a);
    print(b);
    print(tup);

methodnn(1,2,3,5,6,7,9);
#匿名函数
lam=lambda aa,bb:aa+bb;
mu=lam(4,5);
print(mu);





