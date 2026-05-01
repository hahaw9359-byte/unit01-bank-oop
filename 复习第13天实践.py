player_hp = 100
jishuqi = 0
while player_hp > 0:
    jishuqi  = jishuqi +1
    player_hp = player_hp-20
    print(f"当前回合:{jishuqi}")
    print(f"当前生命:{player_hp}")
    if player_hp < 30 :
        print("血量危险!!!,逃跑了")
        break
lianjishu = 0
xiaoboos = 100
for i in range(5):
    lianjishu = lianjishu  +1 
    shanghai = 30 - i*5
    xiaoboos=  xiaoboos - shanghai 
    print(f"第{lianjishu}回合.boos血量:{xiaoboos}")
    if xiaoboos <= 0:
        print("boos 已死")
        break
print(f"一共连击{lianjishu}")
        
        