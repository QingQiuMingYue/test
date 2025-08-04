#反向遍历删除，不影响前面的索引
listname=[1,1,1,1,1,2,2,4,5,6,7,8,9,5,6,7]
x = len(listname)-1#x为索引的长度
while x >= 0:
    if listname[x] == 1:
        del listname[x]
    x -= 1
print(listname)

listname=[1,1,1,1,1,2,2,4,5,6,7,8,9,5,6,7]
listname2 = listname.copy()
for i in listname2:
    if i == 1:
        listname.remove(1)
print(listname)



listname = [1, 1, 1, 1, 1, 2, 2, 4, 5, 6, 7, 8, 9, 5, 6, 7]
for i in range(len(listname) - 1, -1, -1):  # 从后往前遍历
    if listname[i] == 1:
        del listname[i]  # 或 listname.remove(1)
print(listname)