"""
魔法方法__init__实例化对象时会自动调用,如果没有显示定义该方法,那么系统会自动一个
默认的无参数的__init__方法,如果显示定义了init方法,那么系统就不会再为你默认的无参数的init方法
魔法方法__init__实例化对象的同时初始化属性值

万物皆对象,一切事物都是对象

"""
class Student:

    def __init__(self,name,age):
        self.name=name;#初始化变量
        self.age=age;

    def stu_say(self):
        print("Student类中的stu_say");

#实例化对象的同时初始化属性值
stu=Student("jack",30);
print(stu.name);
print(stu.age);
stu.name="rose";#修改name属性值
print(stu.name);

stu2=Student("tom",23);
print(stu2.name);
print(stu2.age);

"""
枪:
属性:枪的名称,颜色,配件
行为:发射子弹
"""
class Gun:
    def __init__(self,gun_name,gun_color):
        self.gun_name=gun_name;
        self.gun_color=gun_color;
            #self.gun_color指的是属性
            #self.gun_color指的是参数只在__init__函数内起作用，方法结束后就会被销毁，
    #     self.属性名 = 参数名
    def gun_send(self):
        print("%s%s发射了子弹"%(self.gun_color,self.gun_name));

g=Gun("m416","粉色的");
print(g.gun_name);
print(g.gun_color);
g.gun_send();

g2=Gun("m24","金色的");
g2.gun_send();