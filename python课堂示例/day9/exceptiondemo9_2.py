"""
python语言并不是把所有类型的异常都已经定义,
在实际企业开发中,如果遇见python解析器没有定义的异常类型
我们也可以自定义异常
在python语言中自定义异常,需要继承Exception

"""
#异常类
"""
class SexException(Exception):
    def __init__(self,msg):
        self.msg=msg;

a=input("请输入性别:");
if a=="男" or a=="女":
    print(a);
else:
    #抛出异常类
    raise SexException("invalid literal for int() with base 10:%s"%a);

a=input("请输入整数:");
#判断它是否是整数,如果是转,如果不是就不转
if isinstance(a,str):#判断前者是否属于后者对象
    b=int(a);
    print(type(b))

else:
    print(type(a));
    print(a)
"""
ls=[1,2,3,4];
ls2=[1,2,3,4];
print(ls==ls2);
print(ls is ls2);
"""
字面值:"=="判断是两个对象的字面值
首地址: is 判断是否两个对象的地址值
"""
#链式赋值
lsx=lsy=[1,2,3]
print(lsx==lsy)
print(lsx is lsy)















