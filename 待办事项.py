tasks = [
    ["写代码",8,"Pending",45.6],
    ["开会",3,"Done",100],
    ["修bug",9,"pending",20.2],
    ["吃饭",2,"done",100]   
]
maxking = -1
maxmane = " "
minking = 999
minname = " "
for task in tasks:
    if task[1] > maxking:
        maxking = task[1]
        maxmane = task[0]
    if task[1] < minking:
        minking = task[1]
        minname = task[0]
print(f"优先级最高:{maxking}任务:{maxmane}")
print(f"优先级最低:{maxmane}任务:{minname}")
zhengshu = []   
for i in tasks:
     gaibian = round(i[3])
     zhengshu.append(gaibian)    
print(zhengshu)
for luoji in tasks:
    名称 = luoji[0]
    优先级 = luoji[1]
    状态 = luoji[2]
    if 优先级 >= 7:
        if 状态.lower() != "done":
            print(f"紧急任务:{名称}")
           
for qiantao in tasks:
    名称,优先级,状态,完成度 = qiantao
    if 优先级 >= 8:
        if 完成度 <50:
            等级= "不落后"
        else:
            等级 = "还行"
    else:
        等级 = "不紧急"     
print(f"{名称}:{等级}") 