
filepath=r"D:\abc\aaa\ddd\josndata.json";
files=open(filepath,"r",encoding="utf-8");
cent=files.read();
print(cent)
print(type(cent))
files.close();

import json
filepath=r"D:\abc\aaa\ddd\josndata.json";
files=open(filepath,"rb");
centx=json.load(files);
print(centx);
print(type(centx))
files.close();