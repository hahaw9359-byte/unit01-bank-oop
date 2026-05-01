from datetime import datetime
import random
class 英雄管理器:
    def __init__(self):
        self.英雄库={}
        self.序号 = 1
        self.创建时间 = datetime.now
    def 添加英雄(self,名字):
        编号 = f"{self.序号:03d}"
        创建时间= datetime.now()
        self.英雄库[编号]={
            "名字" : 名字,
            "血量" : random.randint(80,150) ,
            "创建":创建时间 ,
            "攻击": random.randint(20,40)
        }
        self.序号 +=1
        时间字符串 = 创建时间.strftime("%H:%M:%S")
        print(f"{创建时间}英雄{名字}加入酒馆")
        return 编号
    def 查看存活时间(self,编号):
        """计算英雄存活了多久"""
        英雄 = self.英雄库.get(编号)
        if not 英雄:
            return "无此英雄"
        现在 = datetime.now()
        差值 = 现在-英雄["创建"]
        秒数 = int(差值.total_seconds())
        分钟 = 秒数//60
        剩余秒 = 秒数 % 60
        return f"已存活{分钟}分{剩余秒}秒数"        
酒馆 = 英雄管理器()
编号1 = 酒馆 .添加英雄("亚瑟")
import time
print("等待五秒")
time.sleep(5)
print(酒馆.查看存活时间(编号1))