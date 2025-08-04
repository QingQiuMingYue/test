"""
time模块
"""
#导入模块
import time
#获取当前系统时间
t=time.ctime();
print(t);
t2=time.localtime();
print(t2);
print(t2.tm_year);
print(t2.tm_mon);
print(t2.tm_mday);
#返回自1970年1月1日0时0分0秒以来的毫秒值
m=time.time();
print(m);
tup=(2025,7,30,9,32,00,0,0,0);
t2=time.mktime(tup);
print(t2);
t3=time.gmtime(t2);
print(t3);
#格式化日期
t4=time.strftime("%Y年%m月%d日 %H:%M:%S",t3);
print(t4);
timestr="2025年7月30日";
timeformat="%Y年%m月%d日";
#把字符串日期 解析为日期对象
my=time.strptime(timestr,timeformat);
print(my);
print(type(my));
#休眠
#time.sleep(3);0
print("**********");

from datetime import datetime
#获取当前系统时间
t2=datetime.now();
print(t2);
mm=datetime.strptime("2025年7月30日","%Y年%m月%d日");
print(mm)
print(t2.time());
tt=t2.strftime("%Y-%m-%d");
print(tt);






