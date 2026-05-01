route_db=[
    {"name":"成都","dist_from_prev":0,"climb_from_prev":0,"type":"qidian"},
    {"name":"雅安","dist_from_prev":130,"climb_from_prev":200,"type":"buji/zhusu"},
    {"name":"新沟","dist_from_prev":220,"climb_from_prev":952,"type":"buji/zhusu"},
    {"name":"泸定","dist_from_prev":270,"climb_from_prev":1100,"type":"buji/zhusu"},
    {"name":"康定","dist_from_prev":320,"climb_from_prev":1240,"type":"buji/zhusu"}    
]
podu = list(map(
    lambda x: (x["climb_from_prev"] / x["dist_from_prev"] /10) if x["climb_from_prev"] > 0 else 0 , route_db
    ))
print(podu)
shaixuan = list(filter(lambda x : x> 0 , podu))
print(shaixuan)
paixu = sorted(route_db,key=lambda x: (x["climb_from_prev"] / x["dist_from_prev"] / 10) if x["climb_from_prev"] > 0 else 0 ,reverse=True)
print(paixu)
def mark_hard_sections():
     for bianli in route_db:
        climb_rate = (lambda x :x (bianli["climb_from_prev"] / bianli["dist_from_prev"] / 10) if bianli["climb_from_prev"] > 0 else 0,bianli)
        if climb_rate[1]> 0.3:  # Example threshold for a "hard" section
            route_db.append("有坡")
        else:
            route_db.append("无坡")
mark_hard_sections()
print(route_db)