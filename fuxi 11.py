backup_weapon = (" ")
weapons = ["木剑","铁剑","长枪","匕首","魔法书"]
weapons.insert(2,"弓箭")
weapons.remove("木剑")
weapons.insert(0,"精钢剑")
weapons.remove("匕首")
backup_weapon = weapons.pop()
weapons.append("火焰刀")
print("="*30)
print("\n=== 武器巡检开始 ===")
print(f"武器一共有{len(weapons)}把")
if "火焰刀" in weapons:
    print("具备火焰刀")
for index,weaponss in enumerate(weapons,start=1):
    print(f"{index}号位是:{weaponss}")
剑类种类 = 0
for weapon in weapons:
    if "剑" in weapon:
        剑类种类 += 1
        print(f"发现剑类{剑类种类}")
print(f"剑类武器一共{剑类种类}")
print("="*30)
print("=== 打怪 ===")
enemy = input("遭遇敌人：")
enemy_hp= int(input("敌人血量："))
if "史莱姆" in enemy or "僵尸" in enemy:
    print("使用铁剑，物理攻击")
elif "龙" in enemy and enemy_hp >90:
    print("使用长枪，破甲")
elif "幽灵" in enemy:
    print("必须使用魔法书,灵体攻击")
else:
    print("精钢剑,通用")
if enemy_hp < 20 and "火焰刀" in weapons:
    print("可以斩杀")
elif enemy_hp >= 200:
    print("强敌,快跑")
player_hp = 100
jishuqi = 0
while player_hp > 0:
    jishuqi = jishuqi  + 1 
    print(f"第{jishuqi }回合")
    print(f"当前血量{player_hp}")
    if
    