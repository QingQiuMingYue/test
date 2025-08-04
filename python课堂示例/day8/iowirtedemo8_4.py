"""
写入文件:
w 覆盖写,把以前内容清空后再写入
a 续写,再以前内容的基础上 追加写入

写入文件的流程:
1.建立写入的文件
2.获取文件的父级目录
3.判断父级目录是否存在,如果不存在创建父级目录
4.打开文件
5.建立写入的文件内容
6.写入文件
7.关闭流

"""

#建立写入的文件
tofile=r"D:\aaa\222.txt";
#打开文件
files=open(tofile,"a",encoding="utf-8");
#建立写入文件的内容
s="jack,去那了啊?\n";
#写入文件
files.write(s);
#关闭流
files.close();
"""
写入文件时,文件是不一定存在的

"""
#导入os模块
import os
#写入文件 D:\abc\aaa\ddd\ 父级目录
filepath=r"D:\abc\aaa\ddd\111.txt";
#获取父级目录dirname(filepath)
parent_path=os.path.dirname(filepath);
#判断父级目录是否存在
if not os.path.exists(parent_path):
    #创建父级目录
    os.makedirs(parent_path);

#打开文件
files=open(filepath,"a",encoding="utf-8");
#建立写入内容
st="静夜思\n床前明月光\n疑是地上霜\n举头望明月\n低头思故乡\n";
files.write(st);
files.close();










