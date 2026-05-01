信息库 = {}
def 添加信息(名字,x,y):
    if 名字 not in 信息库:
        信息库[名字] = set()
    坐标 = (x,y)
    后长度 = len(信息库[名字])
    信息库[名字].add(坐标)
    新长度 = len(信息库[名字])
    if 新长度 > 后长度:
        return True, f"{名字}占领了新{坐标}"
    else:
        return False, f"{名字}重复占领{坐标},不算新占领"
def 查询坐标(名字):
    if 名字 in 信息库:
        return 信息库[名字]
    else:
        return None
def 查询名字(x,y):
    踩过的人 = []
    for 名字, 坐标集合 in 信息库.items():
        if (x,y) in 坐标集合:
            踩过的人.append(名字)
    if 踩过的人:
        return 踩过的人
    else:
        return None
print(添加信息("张三",3,4))
print(添加信息("张三",3,4))
print(添加信息("李四",5,6))
print(添加信息("李四",5,7))
print(添加信息("李四",3,4))
print(查询坐标("张三"))
print(查询坐标("李四"))
print(查询坐标("王五"))
print(查询名字(3,4))