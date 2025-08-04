"""
在自动化测试的过程中,我们需要大量测试用例,如果一个测试用例
书写一个测试函数,这方式是不可取的,我们需要使用参数化

"""
import pytest
import yaml
def add(a,b):
    return a+b;
"""
测试用例:
1.a=1,b=2,预期结果:3
2.a=2,b=4,预期结果:5
3.a=3,b=3,预期结果:6
yaml是一种置标语言,可以很好的兼容python
安装yaml的命令:
pip install pyyaml
yaml文件:
列表格式:-
字典格式:字典名:

"""
#构建测试数据
#listx=[(1,2,3),(2,4,5),(3,3,6)]
#列表格式
#files=open("datayaml.yaml","r",encoding="utf-8");
#listy=yaml.load(files,Loader=yaml.FullLoader);
#字典格式
files=open("dictyaml.yaml","r",encoding="utf-8");
dicty=yaml.load(files,Loader=yaml.FullLoader);

class TestAdd:
    # 使用yaml文件做数据驱动dict格式
    @pytest.mark.parametrize("dictx", list(dicty.values()))
    def test_addu(self, dictx):
        # 字典中取值
        a = dictx['a'];
        b = dictx["b"];
        c = dictx['c'];
        assert add(a, b) == c;


    """
    #使用yaml文件做数据驱动,list格式
    @pytest.mark.parametrize("dictx", listy)
    def test_addu(self,dictx):
        #字典中取值
        a=dictx['a'];
        b=dictx["b"];
        c=dictx['c'];
        assert add(a, b) == c;
    """




    """
    @pytest.mark.parametrize("a,b,c",listx)
    def test_addu(self, a, b, c):
        assert add(a, b) == c;
    """
    """
    @pytest.mark.parametrize("a,b,c",[(1,2,3),(2,4,5),(3,3,6)])
    def test_addq(self,a,b,c):
        assert add(a, b) == c;
    """