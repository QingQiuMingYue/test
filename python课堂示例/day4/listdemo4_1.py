"""
容器的由来:单个变量可以存储信息,但是如果有批量数据需要存储,单个变量在存储空间和时间上不太适用,
此时我们就可以使用容器来完成。
python语言中的容器:
list(列表),tuple(元组),set(集合),字典(dict)
容器的特点:
1.创建容器
声明list的语法:
列表名=[元素1,元素2,...,元素n];
比如:
listname=["jack","rose"];
声明一个空list:列表名=[];
1.添加:insert/append/extend
listname.insert(index,object);功能:在列表指定索引位置添加数据.
listname.append(object);功能:在列表末尾追加元素
listname.extend(list);功能:向列表中添加指定列表中的元素

2.删除:delete/pop/remove
listname.pop(index);功能:根据索引删除列表中的元素
listname.pop();功能:删除列表中最后一个元素
listname.remove(object);功能:删除列表中首次出现的元素
del 列表名[index];功能:根据索引删除列表中的元素
listname.clear();功能:清空列表中的元素

3.修改:
listname[index]=object;功能:根据索引修改元素
4.查询:index
value listname[index];功能:根据所以获取元素
index listname.index(object);功能:返回指定元素首次出现的索引
index listname.index(object,start,stop);功能:返回从指定索引开始,到指定索引处结果,首次出现元素的索引
c listname.count(object);功能:返回指定元素出现的次数
length len(listname);功能:返回列表的长度
5.排序
listname.reverse();功能:反转排序列表
listname.sort(reverse=True);功能:排序:reverse=True是降序排列,False是升序排列,如果不写默认升序排列
listname.copy();功能:复制列表

list特点:
list可以存储任何数据类型,一个列表中也可以存储不同类型的数据.
但是一般情况下,一个列表中要存储相同类型的数据
1.有序的.指的添加数据和取出数据的顺序是一致的,先进先出,后进后出的原则。
2.元素允许重复的。
3.列表中第一个元素的索引从0开始,列表中最后一个元素的索引是:列表的长度-1
4.列表是可变数据
5.列表数据的操作,要根据索引去找值,不要根据值去找索引

"""
#声明一个list列表
listnames=["jack","rose","tom","lucy","jack","lili","jack","rose"];
print(listnames);
#在指定位置添加元素
listnames.insert(1,"张三");
print(listnames);
#在列表末尾追加元素
listnames.append("李四");
print(listnames);
listx=["王五","赵六"];
#向列表中添加指定列表中的元素
listnames.extend(listx);
print(listnames);
#根据索引删除元素
listnames.pop(1);
print(listnames);
#删除列表末尾的元素
listnames.pop();
print(listnames);
#删除列表中,首次出现的指定元素
listnames.remove("jack");
print(listnames);
#根据索引删除列表中的元素
del listnames[2];
print(listnames);
#根据索引修改元素
listnames[2]="白酒";
print(listnames);
#根据索引获取值
name=listnames[1];
print(name);
#返回元素首次出现的索引
a=listnames.index("rose");
print(a);
b=listnames.index("rose",0,3);
print(b);
#返回指定元素出现的次数
x=listnames.count("rose");
print(x);
#返回列表中元素的长度
le=len(listnames);
print(le)
print(listnames);
#反转排序
listnames.reverse();
print(listnames);
listnamex=[12,3,4,5,9,80,45];
print(listnamex);
#排序:reverse=True是降序排列,False是升序排列,如果不写默认升序排列
listnamex.sort(reverse=True);
print(listnamex);
#复制列表
listnamey=listnamex.copy();
print(listnamex)
print(listnamey);
#清空列表
listnamex.clear();
print(listnamex);



