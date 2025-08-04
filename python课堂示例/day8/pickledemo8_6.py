"""
序列化:把有序的数据序列保存到指定位置,进行持久化保存

反序列化:把指定位置的有序数据序列,加载至内存 重新构建对象

在其他语言中如果进行序列化和反序列化 需要实现标示型接口
python语言中进行序列号和反序列化,需要使用pickle模块

使用pickle模块进行序列化时,有加密的功能

"""
import pickle
import os
#写入文件
writefile=r"D:\abc\aaa\ddd\dictdemo.txt";
parent_file=os.path.dirname(writefile);
if not os.path.exists(parent_file):
    os.makedirs(parent_file);

files=open(writefile,"wb");
dictx={"name":"jack","age":23};
dicty={"name":"rose","age":23};
dictxy={"uname":dictx,"unmae2":dicty}
#strx="人生苦短,我用python";
pickle.dump(dictxy,files);
files.close();


rederfile=r"D:\abc\aaa\ddd\dictdemo.txt";
redfile=open(rederfile,"rb");
cent=pickle.load(redfile);
print(cent);
print(type(cent))
redfile.close();








