__all__ = ['英雄管理器']
class 英雄管理器:
    def __init__(self):
        self.英雄库={}
        self.序号 = 1
    def 添加英雄(self,名字,血量 = 100):
        编号 = f"h{self.序号:03d}"
        self.英雄库[编号] = {
            "名字": 名字,
            "血量": 血量
        }
        self.序号 +=1
        return 编号
    def 查看(self,编号):
        return self.英雄库.get(编号)
def 辅助工具():
    return "我只是辅助工具"
    
if __name__ == "__main__":
    print(">>>直接运行模式(模块自测)")
    酒馆 = 英雄管理器()
    print(酒馆.添加英雄("鲁班", 80))
    print(酒馆.添加英雄("概论",90))
    print(酒馆.英雄库)