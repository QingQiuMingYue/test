"""
如果需要调用其他模块中的代码,需要导入模块
包:包是分类管理文件的工具,类似于windows中的文件夹
包名的命名规范:
包名要简短,尽量能表达包的作用,包名所有字母都小写
特殊情况下可以使用下划线
类名使用大驼峰,变量和函数使用蛇型,常量所有字母大写
模块名命名规范:模块所有字母都小写,特殊情况下可以使用下划线
模块名一般情况下都是该模块的作用名
import 模块名
from 包名 import 模块名
"""
#导入模块
from python课堂示例.day9.test import modeldemoa

#使用模块名.函数名
modeldemoa.mthod_a();
from python课堂示例.day9.test import modeldemob
from test import modeldemob
modeldemob.method_b();

import pytest





