# mytool.py
print(">>> 这行字什么时候出现？")  # 注意这个print的位置，不在函数里

tasks = []  # 一个列表，相当于这个文件的"储物柜"

def add(x):
    tasks.append(x)
    return f"添加了{x}，现在有{len(tasks)}个"
 