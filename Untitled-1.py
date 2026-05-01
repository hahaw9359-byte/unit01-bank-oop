class renwu:
    def __init__(self,人物,hp):
        self.人物 = 人物
        self.hp = hp
    def __repr__(self):
        return f"{self.人物}(HP:{self.hp},生命:{getattr(self, '生命值', '无')})"
renwuqun = [renwu(f"{i}",1000) for i in range(5)]
print(renwuqun)
xuetiao = [200,600,500,400,900]
for renwus in range(len(renwuqun)):
    renwuqun[renwus].生命值  = xuetiao[renwus]
print(renwuqun)

for h in renwuqun:
    print(h.人物,h.生命值,h.hp)
    ### 理解专人专项，也就是每个人添加自己的独一属性，每个人在哪里