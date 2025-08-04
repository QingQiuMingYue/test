"""
面向对象三大特征:
1.封装,提高代码的安全性
2.继承,提高代码的复用性和可扩展性
3.多态
Animal类:
属性:name
行为:eat

cat类:
属性:name
行为:eat,sleep,catch_mouse
dog类:
属性:name
行为:eat,bite,
pig类:
属性:name
行为:eat,sleep,arch_cabbage
通过上边的事物类,可以发现,同类事物既有相同性,又有异同性
此时,把同类事物具有的相同性向上抽象,就形成了该类事物的父类

继承:新类可以从现有的类向外派生这样的过程叫做继承
新类被称为子类,现有的类称为夫类
python语言继承的语法:
class 子类名(父类名,父类名,父类名n):
python支持多继承
一个子类可以继承多个父类
一个父类可以有多个子类
子类继承父类非私有的属性和行为,子类继承父类私有属性的setter和gettr方法
继承具有传递性的
python3所有的类都直接继承或者间接继承object类
如果一个类没有显示继承某个类时,默认继承object类
object是所有类的超类/基类/父类
子类除了从父类继承的属性和行为外,还可以扩展自己特有的属性和行为这称为子类扩展
子类从父类继承的某个实例方法不满足子类的需求时,可以对父类的方法进行重新实现,
这称为方法重写/方法覆盖/方法覆写override/overriding
子类如果没有重写父类方法,那么调用的父类继承
如果子类重写了父类方法,那么子类调用自己重写的方法

多态产生的前提:
1.继承
2.方法重写
3.向上转型

super指向父类对象
子类调用父类的函数:super().函数名([参数列表]);
self表示当前对象

"""

class Animal:

    def __init__(self,name):
        self.name=name;


    def eat(self):
        print("动物就喜欢吃!");
        #pass

class Cat(Animal):

    #重写父类方法
    def eat(self):

        print("猫喜欢吃鱼");

    #子类扩展的行为
    def catch_mouse(self):
        print("猫会捉老鼠");
        self.eat();#调用自己的
        super().eat();#调用父类函数

class Dog(Animal):
    # 重写父类方法
    def eat(self):

        print("狗喜欢吃排骨");

    def bite(self):
        print("狗会咬人");

class Pig(Animal):
    # 重写父类方法
    def eat(self):
        print("猪喜欢吃白菜");

    def arch_cabbage(self):
        print("猪会拱白菜");



a=Animal("动物");
print(a.name);
a.eat();

c=Cat("咖啡猫");
c.eat();
c.catch_mouse();
d=Dog("癞皮狗");
d.eat();
p=Pig("霸王猪");
p.eat();
print("**************")
#多态
m=Animal("动物");
m.eat();
m=Cat("狸花猫");
m.eat();
m=Pig("小猪");
m.eat();
m=Dog("蛤蟆狗");
m.eat();
print("***********")
k=Cat("小花猫");
k.catch_mouse();











