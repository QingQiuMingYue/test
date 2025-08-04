import yaml#导入yaml模块

files=open("datayaml.yaml","r",encoding="utf-8");#打开yaml文件
listx=yaml.load(files,Loader=yaml.FullLoader);#Loader=yaml.FullLoader 完全加载ymal文件
print(listx);#[{'a': 1, 'b': 2, 'c': 3}, {'a': 2, 'b': 4, 'c': 5}, {'a': 3, 'b': 5, 'c': 8}]
print(type(listx));#<class 'list'>



files=open("dictyaml.yaml","r",encoding="utf-8");
listx=yaml.load(files,Loader=yaml.FullLoader);#Loader=yaml.FullLoader 完全加载
print(listx);#值的形式为字典套子典{'dict1': {'a': 1, 'b': 3, 'c': 4}, 'dict2': {'a': 3, 'b': 4, 'c': 5}, 'dict3': {'a': 5, 'b': 2, 'c': 6}}
print(type(listx));#值的类型为字典<class 'dict'>

#获取字典值
print(listx.values())#获取字典值dict_values([{'a': 1, 'b': 3, 'c': 4}, {'a': 3, 'b': 4, 'c': 5}, {'a': 5, 'b': 2, 'c': 6}])
mm=listx.values()
print(type(mm));#<class 'dict_values'>
#把字典转换为list
tt=list(mm)
print(type(tt))#<class 'list'>
print(tt)#[{'a': 1, 'b': 3, 'c': 4}, {'a': 3, 'b': 4, 'c': 5}, {'a': 5, 'b': 2, 'c': 6}]

