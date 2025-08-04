"""
set集合{}
set集合特点:
1.set集合是无序的。指的是添加元素和取出元素的顺序是不一致。
2.set集合是不允许元素重复的.
3.set集合是可变数据类型

set集合声明的语法:
setname={元素,元素,元素};
比如:setname={"jack","rose","lucy"};

列表转换为set集合使用set()
"""
setname={"jack","rose","lucy","李四","王五","赵六","孙八"};
print(type(setname));
print(setname);
#添加元素
setname.add("张三");
print(setname);
#删除元素
setname.remove("张三");
print(setname);
#随机删除一个元素
setname.pop();
print(setname);
#遍历set集合
for name in setname:
    print(name);

"""
listname=["jack","rose","lucy","jack","李四","王五","赵六","jack","李四","孙八"];
"""
listname=["jack","rose","lucy","jack","李四","王五","赵六","jack","李四","孙八"];
print(listname);
#需求list列表中重复的元素
seta=set(listname);
print(seta);
lista=list(seta);
print(lista);
tuplea=("jack","rose","lucy","jack","李四","王五","赵六","jack","李四","孙八");
setb=set(tuplea);
print(setb);
print(tuple(setb));

































