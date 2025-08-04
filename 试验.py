ll = {1,7,8,5,'张三','里斯','拉力赛','王五'}
print(ll)
ll.update([123,456,789])
print(ll)

# ls = list(ll)
# print(ls)
pp=int("123")
print(pp)

s = "Hello, World!"
print(s[4:8])
print(s[-9:-5])
print(s[3:-2])
# 提取索引 0 到 4（不包含 5）
print(s[0:5])  # 输出: "Hello"

# 从开头到索引 5（不包含 6）
print(s[:5])  # 输出: "Hello"

# 从索引 7 到末尾
print(s[7:])  # 输出: "World!"

# 提取整个字符串（等价于 s[:]）
print(s[:])  # 输出: "Hello, World!"

def methodx(a):#a=ls=[12,3,4,5]
    print(a);
    a.append(6);
    print(a);

ls=[12,3,4,5];#可变类型传递参数
methodx(ls);
print(ls);

ls2=[3,4,5];
def methodz(aa):#aa=ls2=[3,4,5]
    aa=[34,5,7];#aa=[34,5,7]
    print(aa);
    aa.append(67);
    print(aa);

methodz(ls2);
print(ls2);



dictperson={"id":1,"name":"老王","age":20,"address":"隔壁","hobby":["抽烟","喝酒","烫头发"]};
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

