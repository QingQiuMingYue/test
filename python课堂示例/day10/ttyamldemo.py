#导入yaml模块
import yaml
#打开yaml文件

files=open("datayaml.yaml","r",encoding="utf-8");
listx=yaml.load(files,Loader=yaml.FullLoader);#Loader=yaml.FullLoader 完全加载
print(listx);
print(type(listx));

files=open("dictyaml.yaml","r",encoding="utf-8");
listx=yaml.load(files,Loader=yaml.FullLoader);#Loader=yaml.FullLoader 完全加载
print(listx);
print(type(listx));
#获取字典值
print(listx.values())
mm=listx.values()
#把字典转换为list
tt=list(mm)
print(type(tt))
print(tt)

