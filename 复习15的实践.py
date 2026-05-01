def shanghuajisuan(shanghai,huihe):
        shijishanghai = shanghai - huihe*5
        if shijishanghai < 10:
            return 10
        else:
            return shijishanghai
        
print(shanghuajisuan(30,5))
def fengzhuangif(guaiwu,xueliang):
    if xueliang >150:
        return "强敌快跑"
    if  "史莱姆" in guaiwu or "僵尸" in guaiwu:
        return "铁剑" "玻璃大炮"
    elif "恐龙" in guaiwu and xueliang>90:
        return "无敌宝剑"
    elif "恐龙" in guaiwu and xueliang>0:
        return "长枪"
    elif "幽灵" in guaiwu:
        return "魔法书"
    else:
        return "木剑"
    
print(fengzhuangif("恐龙",60)) 
print(fengzhuangif("幽灵",150))
print(fengzhuangif("史莱姆",100))