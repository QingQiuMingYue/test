"""
容器:list、tuple、set、dict
list:[value,value];
tuple:(value,value);
set:{value,value};
描述一个人:
id:1
name:老王
age:20
sex:男
address:隔壁
hobby:抽烟、喝酒、烫头发

listperson=[1,"老王",20,"男","隔壁",["抽烟","喝酒","烫头发"]];
如果使用list,tuple,set存储,但是元素数据类型不统一,这就为后期操作造成一定困难
此时可以使用键值映射的方式进行存储,
python语言中称为dict字典
在其他语言中称为Map集合

声明字典的语法:
dictname={key:value,key:value};
dictperson={"id":1,"name":"老王","age":20,"address":"隔壁","hobby":["抽烟","喝酒","烫头发"]};


字典中的键统一采用字符串类型,值可以是任意类型
字典中的value是可以重复的,但是键必须是唯一的
字典中获取数据,要根据键获取值,不要根据值取找键
字典中的键重复,值覆盖

字典是有序的。
1.获取
value dictname.get(key);功能:根据键获取对应的值,如果键不存在,返回None
value dictname[key];功能:根据键获取对应的值,如果键不存在,会报错
2.修改/添加
dicntname[key]=value;功能:如果键存在,根据键,修改值,如果键不存在就是向字典中添加键值对
3.删除
dictname.pop(key);功能:根据键删除键值对

"""
dictperson={"id":1,"name":"老王","age":20,"address":"隔壁","hobby":["抽烟","喝酒","烫头发"]};
print(dictperson);
#根据键 获取值
valuea=dictperson.get("name");
print(valuea);
#根据键获取值
valueb=dictperson["name"];
print(valueb);
#根据键修改值
dictperson["name"]="jack";
print(dictperson);
dictperson.pop("name");
print(dictperson);
dictperson["name"]="张三";
print(dictperson);
dictperson["name"]="李四";
print(dictperson);
#遍历字典 for in
for dictkey in dictperson:
    #根据键获取值
    dictvalue=dictperson.get(dictkey);
    print(dictkey,dictvalue);

print("*****************");
#获取字典中,所有的键
dictkes=dictperson.keys();
#遍历
for x in dictkes:
    y=dictperson.get(x);
    print(x,y);
print("*****************");
#获取列表中所有的键值对
dictitems=dictperson.items();
for key,value in dictitems:
    print(key,value);






