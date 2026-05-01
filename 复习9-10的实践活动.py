raw_date = [
    "   张三  ,   85.5   ,92",
    "  LiSi,缺,88",
    "   王五 ,None,   缺 ",
    "赵六,100,100",
]    #  原始数据，不能在这里修改

def sanitize(value,target_type="str"):
    value = value.strip()
    if value in [" ","缺","none","NONE"]:
        return None
    if target_type == "float":
        try:
            return float(value)
        except ValueError:
            return None
    return value
cleaned_data = []
for line in raw_date:
    parts = line.split(",")
    name = sanitize(parts[0],"str")
    chinese = sanitize(parts[1],"float")
    mach = sanitize(parts[2],"float")
    cleaned_data.append([name,chinese,mach])
print("看看循环：",line)
print("原始数据:",raw_date)
print("清洗后:",cleaned_data)
