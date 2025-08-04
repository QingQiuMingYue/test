
"""
异常 Exception:就是程序在运行过程中出现的例外,比如:用户错误操作
错误 Error/ err:语法错误,内存溢出
try:
    可能出现异常的程序代码块;
except (异常类型,异常类型,异常类型) as 异常名:
    处理异常的代码块
else:
    不出现异常,执行else语句,如果出现异常,else语句不会被执行
finally:
    无论异常是否发生,总会被执行的程序语句,一般用来关闭资源的


try:
    可能出现异常的程序代码块;
except (异常类型) as 异常名:
    处理异常代码
except 异常类型 as 异常名:
    处理异常代码
except 异常类型 as 异常名:
    ...

"""
try:
    a = input("请输入整数:");
    b = int(a);
    print(b);
except (ValueError,FileNotFoundError) as exp:
    #print("你输入的不是整数");
    print(exp);#输出异常信息

else:
    print("else语句");
finally:
    print("finally语句");