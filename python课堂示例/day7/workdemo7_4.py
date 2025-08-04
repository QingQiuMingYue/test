"""
作业:某次考试结束,每个班都有一个成绩表，
统计每个班的最高的最高分,最低分,总分以及平均分。
"""
#定义类
class Student:
    def __init__(self,class_name,stu_name,stu_score):
        self.class_name=class_name;
        self.stu_name=stu_name;
        self.stu_score=stu_score;

#创建列表用来存储学生成绩
listscore=[];
#向列表中添加学生成绩对象
listscore.append(Student("测试梁山班","宋江",70));
listscore.append(Student("测试梁山班","吴用",80));
listscore.append(Student("测试梁山班","李逵",50));
listscore.append(Student("测试西游班","悟空",92));
listscore.append(Student("测试西游班","唐僧",72));
listscore.append(Student("测试西游班","八戒",59));
listscore.append(Student("测试西游班","沙僧",80));
listscore.append(Student("测试梁山班","武松",80));
listscore.append(Student("测试梁山班","大朗",60));
listscore.append(Student("测试梁山班","门庆",72));
listscore.append(Student("测试梁山班","金莲",77));
listscore.append(Student("测试三国班","曹操",77));
listscore.append(Student("测试三国班","诸葛亮",98));
listscore.append(Student("测试红楼班","王熙凤",88));
listscore.append(Student("测试红楼班","林黛玉",70));






#创建字典,用班级名称作为键,最高分作为值,统计最高分
max_dict={};
#创建字典 用班级名称作为键,最低分作为值,统计最低分
min_dcit={};
#创建字典,用班级名称作为键,分数作为值,统计总分
sum_dict={};
#创建字典,用班级名称作为键,总人数作为值,统计总人数
num_dict={}

#遍历列表
for stu in listscore:
    #统计最高分,把班级名称作为键,去max_dict字典中获取值
    max_value=max_dict.get(stu.class_name);
    #判断班级里面有没有人
    if max_value!=None:
        #判断谁的分数高
        if stu.stu_score>max_value:
            #把班级名称做键,分数作为值,添加到max_dict字典,键重复,值覆盖
            max_dict[stu.class_name]=stu.stu_score;

    else:#说明班级没有人,你就是最高分
        max_dict[stu.class_name] = stu.stu_score;
    #把班级名称作为键,去min_dict字典中 获取值
    min_value=min_dcit.get(stu.class_name);
    if min_value!=None:
        if stu.stu_score<min_value:
            min_dcit[stu.class_name]=stu.stu_score;
    else:
        min_dcit[stu.class_name]=stu.stu_score;

    #把班级名称作为键,去统计总分的字典中获取值
    sum_value=sum_dict.get(stu.class_name);
    if sum_value==None:#说明他是班里的第一个人
        #把班级名称作为键,考试成绩作为值 添加到统计分数的字典中
        sum_dict[stu.class_name]=stu.stu_score;
        #把班级名称作为键,人数作为值添加到统计人数的集合中
        num_dict[stu.class_name]=1;
    else:#班级里有其他人了
        #把以前的分数+自己的 添加到统计分数的集合中
        sum_dict[stu.class_name]=stu.stu_score+sum_value;
        #获取以前的总人数
        num_value=num_dict.get(stu.class_name);
        num_dict[stu.class_name]=num_value+1;



#遍历最高分字典
for k,v in max_dict.items():
    print(k,v);
print("***********")
#遍历最低分字典
for k,v in min_dcit.items():
    print(k,v)

#遍历总分
for k,v in sum_dict.items():
    print(k,v,v//num_dict.get(k));







