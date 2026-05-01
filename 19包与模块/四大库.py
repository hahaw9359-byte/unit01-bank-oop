import random
def 生成随机英雄():
    名字 = "随机英雄"   
    血量 = random.randint(80,150)
    攻击 = random.randint(40,80)
    防御 = random.randint(20,40)
    return {"名字":名字,"血量":血量,"攻击":攻击,"防御":防御}
for i in range(3):
    英雄 = 生成随机英雄()
    print(英雄)
    print(f"英雄{i+1}:血量{英雄['血量']},攻击{英雄['攻击']},防御{英雄['防御']}")
    
职业列表 = ["战士","法师","刺客","射手","坦克"]
def 生成带职业英雄():
    职业 = random.choice(职业列表)
    return f"英雄职业{职业}"
for i in range(10):
    print(生成带职业英雄())
    
出场顺序 =  ["亚瑟","鲁班","后羿","妲己","赵云"]
print(f"原始出场顺序:{出场顺序}")
random.shuffle(出场顺序)
print(f"打乱的出场顺序{出场顺序}")
random.shuffle(出场顺序)
print(f"第三次打乱{出场顺序}")

英雄池 = ["亚瑟","鲁班","后羿","妲己","赵云","孙尚香","李白"]

def 随机组队(人数 = 3):
    队伍 = random.sample(英雄池,人数)
    return 队伍
print(f"第一次组队:,{随机组队(3)}")
try:
    print("抽八个:",随机组队(8))
except  ValueError as s:
    print(f"报错:{s}")
    
def 测试种子(种子值):
    print(f"\n=== 种子{种子值}===")
    random.seed(种子值)
    
    属性a = random.randint(80,150)
    职业a = random.choice(职业列表)
    print(f"第一个英雄:血量{属性a},职业{职业a}")
    random.seed(种子值)
    属性b= random.randint(80,150)
    职业b = random.choice(职业列表)
    print(f"重新播种后:血量{属性b},职业{职业b}")
    print(f"是否相同:{属性a}=={属性b}and {职业a}=={职业b}")

print(测试种子(42))
print(测试种子(111))