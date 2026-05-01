class ce:
    def __init__(self,名字,存款):
        self.名字 = 名字
        self.存款 = 存款
acc1 = ce("张三",10000) 
print(acc1.__dict__)
class_keys  = [k for k in ce.__dict__.keys() if not k.startswith('_ _ ')]
print(class_keys)

class testself:
    def __init__(self,名字):
        print (id(self))
        self.名字= 名字
        print(id(self))
acc2 = testself("张三")
acc3 = testself("李四")
print(id(acc2))
print(id(acc3))

class bankaccount:
    def __init__(self,名字,存款):
        self.名字 = 名字
        self.存款 = 存款
    def deposit(self,存款):
        self.存款 += 存款
acc4 = bankaccount("王五",100000)
acc5 = bankaccount("赵六",1000000000000000)
qu = acc4.deposit
qu2 = acc5.deposit
print("函数代码是同一个？",qu.__func__ is qu2.__func__)     
print("绑定示例是同一个?",qu.__self__ is qu2.__self__)   
print(qu.__self__.名字)
print(qu2.__self__.名字)

class safeaccount:
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance
    def deposit(self,amount):
        if not isinstance(amount,(int,float)):
            raise TypeError("只收数字")
        if amount < 0:
            raise ValueError("想存负数，当场暴毙")
        
        self.balance += amount
        print(f"{self.owner}存入{amount},余额:{self.balance}")
        return self.balance
    def __str__(self):
        return f"{self.owner}:{self.balance}"
    def __repr__(self):
        return f"safeaccount{self.owner}:{self.balance}"
acc7 = safeaccount("孙琪",100000)
print(acc7)
acc7.balance= 5000
print(acc7)
try:
    acc7.deposit(-100)
except ValueError as e:
    print("捕获异常",e)
print(acc7) 
try:
    acc7.deposit("sadasd")
except TypeError as e:
    print("抓到了",e)
print(acc7)
acc7.deposit(1000)
print(acc7)

class piliang:
    def __init__(self,名字,金额):
        self.名字 = 名字
        self.金额 = 金额
    def __str__(self):
        return f"{self.名字}:{self.金额}"
    def __repr__(self):  # 改这个，或者直接循环打印单个元素
        return f"{self.名字}:{self.金额}"
acc8 = [piliang(f"{i}",10000) for i in range(100)]
    
print(acc8)


hero1 = {"name": "亚瑟", "hp": 1000}
hero2 = {"name": "鲁班", "hp": 800}
hero3 = {"name": "妲己", "hp": 900}
hero1["defense"] = 50
hero2["defense"] = 30
hero3["defense"] =20
heros = [hero1,hero2,]

class 英雄:
    def __init__(self,名字,hp,defense):
        self.名字 = 名字
        self.hp = hp
        self.defense = defense
    def __repr__(self):
        return f"{self.名字}:{self.hp}:{self.defense}"
hero1=英雄("亚瑟",1000,50)
hero1.deee = 60
print(hero1)
hero1 = 英雄("亚瑟", 1000, 50)
hero2 = 英雄("鲁班", 800, 30)
hero3 = 英雄("妲己", 900, 20)

# 批量添加新属性（比如 armor）
heroes = [hero1, hero2, hero3]
for hero in heroes:
    hero.armor = 100  # 统一值，也可以按名字不同赋值

print(heroes)  # 100
            
        