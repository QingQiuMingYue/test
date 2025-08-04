"""
数据类型:int、float、str、bool、None、list、tuple、set、dict
声明字符串的语法:
strname="abc";
strname='abc';

字符串可以包含任何数据类型,使用单引号或者双引号
字符串第一个字符索引从0开始,最后一个字符索引是长度-1
str是不可变数据类型,无论怎么操作,字符串本身不会发生变化,返回的都是一个新的字符串

不可变类型:int、float、str、tuple、bool、None
可变类型:list、set、dict、object


"""
#声明一个字符串
strname="pythonhello.txt";
#根据索引获取字符
a=strname[1];
print(a);
print(strname);
#统计指定字符 出现的次数
b=strname.count("h");
print(b);
#查找指定字符 首次出现的索引
c=strname.index("h",1,4);
print(c);
#查找指定字符 首次出现的索引,如果字符不存在 则返回-1
d=strname.find("a",4,6);
print(d);
#判断字符串是否以指定的字符结尾
x=strname.endswith(".txt");
print(x);
#判断字符串是否以指定的字符开头
y=strname.startswith("py");
print(y);
#替换
stuname2=strname.replace("h","H");
print(strname);
print(stuname2);
#判断字符串是否是数字
x="24".isdigit();
print(x);
#判断字符串是否是字母
y="ahh米".isalpha();
print(y);
#判断字符串是否是小写
m="A".islower();
print(m);
#判断字符串是否是大写
m2="NN".isupper();
print(m2);
mm="abcDDDD";
#转换为小写
tt=mm.lower();
print(mm);
print(tt);
uu="abcd".upper();
print(uu);
p="nnabcdf".rfind("f");
print(p)
hobby="抽烟,喝酒,烫头发";
#分割
yy=hobby.split(",");
print(yy);
au="   ab  cde    ";
#去掉左边空格
k=au.lstrip()
print(k+"a");
print(au);
#去掉右边空格
au.rstrip();
strname="pythonhello.txt";
#遍历字符串
for x in strname:
    print(x);
print("********");
a=0;
while a<len(strname):
    print(strname[a]);
    a+=1;
print("********");
for b in range(0,len(strname),1):
    print(strname[b]);


