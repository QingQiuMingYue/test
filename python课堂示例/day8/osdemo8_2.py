"""
操作目录的模块:os
python语言路径:
1.r"D:\aaa\bbb"
2."D:\\aaa\\bbb"
3."D:/aaa/bbb"
"""
#导入模块
import os
#path1=r"D:\aaa\bbb";
#path2=r"D:\aaa\ccc";
#重命名
#os.rename(path1,path2);
#path1=r"D:\aaa\ccc\1111.txt"
#path2=r"D:\aaa\ccc\222.txt"
#os.rename(path1,path2);
#path2=r"D:\aaa\ccc\222.txt"
#只能删除文件,不能删除文件夹
#os.remove(path2);
#path1=r"D:\aaa\ccc";
#只能删除文件夹 不能删除文件
#os.rmdir(path1);
#p=r"D:\aaa\mdk";
#创建一级目录的文件
#os.mkdir(p);
p=r"D:\aaa\bbb\ccc\ddd"
#创建多级目录
os.makedirs(p)




