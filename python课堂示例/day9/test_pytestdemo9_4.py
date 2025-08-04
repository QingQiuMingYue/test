"""
使用pytest写测试用例:
文件名:需以test_xx.py开始,或者以_test结尾的py文件
测试类:需以Testxx命名,不能有__init__方法
测试函数:需以test_xx开始

测试用例:
测试数据,预期结果,断言
"""
import pytest
#函数
def add(a,b):
    return a+b;

#测试类
class TestAdd:
    #测试函数
    def test_add(self):
        res=add(10,20);
        #断言
        assert res==30;

    def test_add2(self):
        re=add(2,4);
        assert re==5;







