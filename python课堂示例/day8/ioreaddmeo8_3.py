"""
读写文件使用流:i/o inputstream/outputstream
python读取文件:
1.建立待读取的文件,文件必须是存在的
2.打开文件
读取的什么类型的文件,纯文本 r encoding="utf-8"
rb 二进制读取

3.读取文件
4.输出结果
5.关闭资源

"""
#建立读取的文件
filepath=r"D:\aaa\bbb\ccc\ddd\111.txt";
#打开文件
files=open(filepath,"r",encoding="utf-8");
#print(files);
#print(dir(files))
#读取文件
txt=files.read();
#输出读取的内容
print(txt);
#关闭流
files.close();












