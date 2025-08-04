"""
对象的生命周期:
1.初始化 __init__
2.服务
3.销毁 __del__


"""
class Student:
    def __init__(self):#初始化
        print("__init__");

    def __del__(self):#销毁
        print("del函数");

    def __str__(self):#对象名的首地址
        return "a";

    def say(self):
        print("say函数");

stu=Student();#初始化
stu.say();#服务
print(stu);

"""
面向对象三大特征:
1.封装
2.继承
3.多态

python语言中属性有两种访问权限:
1.公共的
2.私有的

把属性和行为私有化,达到封装的目的,属性一旦私有化,就应该对外界提供公共的setter和getter函数,
以便于外界对属性的设置和获取
getter方法的书写:
1.声明函数的关键字def
2.函数名:get_属性名,比如:get_name
3.参数列表:getter方法没有参数
4.返回值:getter有返回值,返回你的属性值

setter函数的书写:
1.声明函数的关键字:def
2.函数名:set_属性名:比如:set_name
3.参数列表:1有个参数
4.返回值:setter函数没有返回值

私有化属性:__属性
私有化函数:def __函数名():
函数一旦私有化,外界无法访问,只能在本类内部使用,一般情况下,函数封装要慎重


"""
class Person:
    def __init__(self,name,sex,age):
        self.__name=name;#私有属性
        self.__sex=sex;
        self.__age=age;

    #getter方法
    def get_name(self):
        return self.__name;

    #setter方法
    def set_name(self,name):
        self.__name=name;

    def get_sex(self):
        return self.__sex;

    def set_sex(self,sex):
        self.__sex=sex;

    def get_age(self):
        return self.__age;

    def set_age(self,age):
        self.__age=age;


    def __stu_say(self):
        print("Student类中stu_say函数");

p=Person("jack","男",20);
n=p.get_name();#调用getter方法 获取属性值
print(n);
#调用setter方法设置属性值
p.set_name("rose");
print(p.get_name());
#p.stu_say();











