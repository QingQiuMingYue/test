"""
实例函数:
带有self参数的函数称为实例函数

实例函数调用:通过对象名.函数名

类函数:有一个参数cls,class简写
需要一个@classmethod装饰器

静态函数:@staticmethod装饰器

实例函数,静态函数,类函数 都可以使用对象名.函数名进行调用
静态函数,类函数可以直接使用类名.函数名进行调用

作业:某次考试结束,每个班都有一个成绩表，统计每个班的最高的最高分,最低分,总分以及平均分。

"""
class MthodA:
    #实例函数
    def self_mothod(self):
        print("实例函数self_method");

    @classmethod#类函数装饰器
    def class_method(cls):#类函数
        print("class_method");

    @staticmethod#静态函数装饰器
    def static_method():#静态函数
        print("static_method");

#创建对象
a=MthodA();
#对象名调用实例函数
a.self_mothod();
#对象名调用类函数
a.class_method();
#使用类名直接调用类函数
MthodA.class_method()
#使用对象名调用静态函数
a.static_method();
#使用类名调用静态函数
MthodA.static_method();
#使用类名调用实例函数
MthodA.self_mothod(a);






