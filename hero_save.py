import json
import os
from datetime import datetime
import random

class 英雄管理器:
    def __init__(self):
        self.英雄库 = {}
        self.序列 = 1
        self.存档目录="hero_save"
        if not os.path.exists(self.存档目录):
            os.makedirs(self.存档目录)
        
    def 添加英雄(self,名字):
        self.创建时间 = datetime.now()
        编号 = f"h{self.序列:03d}"
        self.英雄库[编号]= {
            "名字":名字,
            "血量":random.randint(80,150),
            "攻击":random.randint(30,40),
            "防御":random.randint(15,30),
            "创建":self.创建时间
        }
        self.序列 +=1
        return 编号
    def 保存游戏(self,文件名="game.json"):
        """存档到硬盘"""
        完整路径 = os.path.join(self.存档目录,文件名)
        可存数据 = {}
        for 编号 , 数据 in self.英雄库.items():
            可存数据[编号] = {
                "名字": 数据["名字"],
                "血量": 数据["血量"],
                "攻击": 数据["攻击"],
                "防御": 数据["防御"],
                "创建数据" : 数据["创建"].strftime("%Y-%m-%d %H:%M:%S")
            }            
        with open(完整路径,"w",encoding="utf-8") as f:
            json.dump(可存数据,f,ensure_ascii=False,indent=2)
        print(f"存档完成{完整路径}")
    def 读取游戏(self,文件名="game.json"):
        完整路径 = os.path.join(self.存档目录,文件名)
        if not os.path.exists(完整路径):
            print("没有完整文件")
            return False
        with open(完整路径,"r",encoding="utf-8")as f:
            读取的数据 = json.load(f)
            # 清空当前英雄库，用存档数据重建
        self.英雄库 = {}
    
        for 编号, 内容 in 读取的数据.items():
            self.英雄库[编号] = {
                "名字": 内容["名字"],
                "血量": 内容["血量"],
                "攻击": 内容["攻击"],
                "防御": 内容["防御"],
            # 关键：字符串转回 datetime 对象！
                "创建": datetime.strptime(内容["创建数据"], "%Y-%m-%d %H:%M:%S")
            }

        if self.英雄库:
            最大编号 = max([int(k[1:]) for  k in   self.英雄库.keys()])
            self.序列 = 最大编号 +1
        print(f"读档成功,恢复{len(self.英雄库)}个英雄")
        return True

              
        
# 测试A：先存档
酒馆 = 英雄管理器()
酒馆.添加英雄("赵云")
酒馆.保存游戏()

# 测试B：模拟重启（新建实例，证明数据从硬盘恢复）
print("\n--- 模拟重启 ---")
新酒馆 = 英雄管理器()
新酒馆.读取游戏()  # 应该恢复赵云
print(f"恢复的英雄：{list(新酒馆.英雄库.keys())}")

# 测试C：继续添加，序号应该续上（不是h001，是h002）
新酒馆.添加英雄("吕布")
print(f"新英雄编号：应该是h002")
