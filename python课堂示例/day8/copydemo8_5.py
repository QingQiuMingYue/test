"""
复制文件:
1.建立读取的文件,一定存在的
2.建立写入的文件,文件不一定存在
3.获取写入文件的父级目录,
4.判断父级目录是否存在,如果不存在 创建父级目录
5.打开读取的文件
6.打开写入的文件
7.读写文件
8.关闭资源
"""
import os
"""
#建立读取的文件
#readfile=r"D:\abc\aaa\ddd\111.txt";
#建立写入的文件
#writefile=r"D:\abc\aaa\ddd\333.txt";
#获取写入文件的父级目录
parent_file=os.path.dirname(writefile);
#判断父级目录是否存在
if not os.path.exists(parent_file):
    os.makedirs(parent_file);

#打开读取的文件
files=open(readfile,"r",encoding="utf-8");
#打开写入的文件
tofiles=open(writefile,"w",encoding="utf-8");
#读取文件
rfiles=files.read();
#写入文件
tofiles.write(rfiles);
#关闭资源
files.close();
tofiles.close();
"""

"""
读写模式:
r 读取文本
w 覆盖写入文本
a 续写如文本

rb 二进制读取
wb 覆盖写入二进制
ab 续写入二进制

"""
from datetime import datetime
#获取当前系统时间
dtime=datetime.now();
#建立格式化模式
date_format="%Y年%m月%d日";
#格式化
xx=dtime.strftime(date_format);
#建立读取的文件
readfile=r"D:\abc\aaa\ddd\匿名对象.png";
#建立写入的文件
writefile=r"D:\abc\aaa\ddd\匿名对象副本"+xx+".png";
#获取写入文件的父级目录
parent_file=os.path.dirname(writefile);
#判断父级目录是否存在
if not os.path.exists(parent_file):
    os.makedirs(parent_file);
#打开读取的文件
files=open(readfile,"rb");
#打开写入的文件
tofiles=open(writefile,"wb");
#读取文件
rfiles=files.read();
#写入文件
tofiles.write(rfiles);
#关闭资源
files.close();
tofiles.close();


readfile=r"D:\abc\aaa\ddd\111.txt";
filest=open(readfile,"r",encoding="utf-8");
#读取模式
"""
read()读取文件所有的内容
readline()读取一行
readlines()读取所有行,返回的是list列表
"""

while True:
   w=filest.readline();
   print(w)
   if w=="":
       break

filest.close();








