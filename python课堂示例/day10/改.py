import pytest#导入pytest模块
import yaml#导入yaml模块
def add(a,b):#构建函数add
    return a+b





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



files=open("datayaml.yaml","r",encoding="utf-8");#打开yaml文件
listy=yaml.load(files,Loader=yaml.FullLoader);#Loader=yaml.FullLoader 完全加载ymal文件
print(listy);#[{'a': 1, 'b': 2, 'c': 3}, {'a': 2, 'b': 4, 'c': 5}, {'a': 3, 'b': 5, 'c': 8}]
print(type(listy));#<class 'list'>

# 列表格式
files = open("datayaml.yaml", "r", encoding="utf-8");
listy = yaml.load(files, Loader=yaml.FullLoader);#[{'a': 1, 'b': 2, 'c': 3}, {'a': 2, 'b': 4, 'c': 5}, {'a': 3, 'b': 5, 'c': 8}]
#使用yaml文件做数据驱动,list格式
class TestAdd2:
    @pytest.mark.parametrize("dictx", listy)
    def test_addu(self,dictx):
        #字典中取值
        a=dictx['a'];
        b=dictx["b"];
        c=dictx['c'];
        assert add(a, b) == c;




    
