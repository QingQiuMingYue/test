# mm=10
# while True:
#     w=filest.readline()
#     print(w)
#     if w==b"":
#         break


        # 关键字传参
def methodp (*, namex):
    print(namex)


methodp(namex="李四")


def methodee(name, age=20, *, sex):
    print(name);
    print(age);
    print(sex);


methodee("rose", 30, sex="男");

#匿名函数
lam=lambda aa,bb:aa+bb;
mu=lam(4,5);
print(mu);



dictperson = {"id": 1, "name": "老王", "age": 20, "address": "隔壁", "hobby": ["抽烟", "喝酒", "烫头发"]}
dictitems = dictperson.items()  # 获取所有键值对（返回视图对象）
print(dictitems)
for key, value in dictitems:
    print(key, value)