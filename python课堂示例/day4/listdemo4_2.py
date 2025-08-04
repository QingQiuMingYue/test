"""
面试题:把[1,3,5]和[2,4,6]转换成[1,2,3,4,5,6]
max(listname);功能:返回列表中的最大值
min(listname);功能:返回列表中的最小值
"""
lista=[1,3,5];
listb=[2,4,6];
lista.extend(listb);
lista.sort();
print(lista);
m=max(lista);
print(m);
mi=min(lista);
print(mi);
listnames=["jack","rose","tom","lucy","jeery","jack","张三"];
print(listnames);
#for in循环遍历列表
for name in listnames:
    print(name);
print("*************");
#由于列表是有序的,可以使用索引进行遍历
x=0;
while x<len(listnames):
    print(listnames[x]);
    x+=1;
print("************");
for y in range(0,len(listnames),1):
    print(listnames[y]);
print("************");
#删除列表中所有的jack
listnames=["jack","jack","jack","jack","jack","jack","rose","tom","jack","jack","jack","lucy","jeery","jack","jack","张三"];
listnamem=listnames.copy();#复制一张表
#遍历列表
for name in listnamem:
    #判断
    if name=="jack":
        listnames.remove("jack");

print(listnames);




























