'''
古典问题:有一对兔子,从出生长到第三个月开始,每个月都生一对兔子,
小兔子第三月开始,每个月都生一个对兔子,假如兔子都不死,
问:到第24个月时,每个月的兔子总数是多少对?

分析：

1.声明一个变量存放兔子数量
2.每3个月循环一次
3.完成叠加
4.输出结果

'''


rabnum = 1
mon = 24
while mon >= 1:
    mon -= 2
    rabnum = mon

    sum = rabnum + mon

print(sum)

rabnum = 1
mon = 24
total_sum = 0  # 用一个新变量存储累加和，避免覆盖内置函数 sum()

while mon >= 1:
    mon -= 2
    rabnum = mon  # 更新 rabnum
    total_sum += rabnum + mon  # 累加

print(total_sum)  # 输出最终结果

'''

rabnum = 1
mon = 3
son=mon-2
while mon <= 24:

    rabnum += son
    mon += 1
    son += 1


print(rabnum)
'''