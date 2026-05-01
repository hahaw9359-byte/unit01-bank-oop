# 搜引
文本 = "python"
print(文本[0])
print(文本[-1])
#  切片  [起点:终点:步长] 
print(文本[::1])
print(文本[::2])
print(文本[::3])
print(文本[::-3])
名字 = "张三"
年龄 = "66"
print(f"{名字}今年{年龄}岁")
数字=[3,6,8,4,4,6,8,1]
print(len(数字))
print(文本.upper())
文本大写 = ("PYTHON")
print(文本大写.lower())
去除空格 = ("    666    66  6    ")
print(去除空格)
print(去除空格.strip())
print(f"{3.141596:.2f}")

print(10/3)
print(10//3)
print(10%3)

# 加减乘除
a = 10 
b = 3
print(a+b,a-b,a*b,a/b,a//b,a%b)
# 实际运用场景 

score = input("请输入你的分数")
is_pass = score >=60 
no_pass = score <60  #判断是否及格
print("是否及格:",is_pass)
print