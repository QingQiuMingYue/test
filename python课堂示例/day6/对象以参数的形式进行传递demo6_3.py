#食物类
class Food:
    def __init__(self,food_name):
        self.food_name=food_name;

#动物类
class Animal:
    def __init__(self,animal_name):#animal_name属性
        self.animal_name=animal_name;
    #对象以参数形式进行传递
    def animal_eat(self,food):#f=fo=food,food.food_name="青草"
        # 这里的food只是个名称，实际上在后面已经使用Food函数代替了，所以food.food_name实际上是调用Food函数
        # 里面的food_name,意思就是函数里面套函数
        print("%s正在津津有味的吃%s"%(self.animal_name,food.food_name));

#饲养员类
class Feeder:
    def __init__(self,feeder_name):
        self.feeder_name=feeder_name;
    #f=fo,fo.food_name="青草"
    def feed(self,animal,fo):#a=animal,animal.animal_name="白龙马" ,animal.eat(fo)
        print("%s正在喂%s"%(self.feeder_name,animal.animal_name));
        animal.animal_eat(fo);


#实例化食物类对象
f=Food("青草");
#实例化动物类对象
a=Animal("白龙马");
#实例化饲养员对象
fed=Feeder("八戒");
#调用喂的方法
fed.feed(a,f);
#f对象 food_name="青草";
#a对象 animal_name="白龙马";a对象函数 animal.eat(f);
fed2=Feeder("悟空");
a2=Animal("老虎");
f2=Food("鸡肉");
fed2.feed(a2,f2);


"""
匿名对象:就是名字的对象
类名([参数]);
匿名对象的用法:
1.当对对象模板中的属性或者行为进行一次调用时,可以使用匿名对象
2.匿名对象作为参数进行传递

"""
#使用匿名对象调用对象模板的属性,匿名对象作为参数进行传递
Feeder("悟净").feed(Animal("咖啡猫"),Food("鲤鱼"));

#汽车类
class Car:
    def __init__(self,car_name,car_color):
        self.car_name=car_name;
        self.car_color=car_color;
        print("car类中的__init__")


#改装的函数
def  car_refit(car):
    car.car_name="法拉利";
    car.car_color="红色的";
    print("你的汽车已经改装为%s%s"%(car.car_color,car.car_name));

print("*************")
#实例化对象
car=Car("奥迪","灰色的");
c_name=car.car_name;
print(c_name);
c_color=car.car_color;
print(c_color);
print("************")
#匿名对象
Car("bmw","白色的");
m=Car("bmw","白色的").car_name;
print(m);
t=Car("bmw","白色的").car_color;
print(t);
#调用改装的方法
car_refit(car);
car_refit(Car("比亚迪","白色的"));#匿名对象作为参数进行传递






