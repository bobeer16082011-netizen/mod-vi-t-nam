$execute positioned ~ ~$(h) ~ if entity @e[type=minecraft:armor_stand,tag=vn_seat,distance=..0.3] run return run function vn4:decor/occupied
$summon minecraft:armor_stand ~ ~$(h) ~ {Marker:1b,Invisible:1b,NoGravity:1b,Silent:1b,Invulnerable:1b,Tags:["vn_seat","vn_seat_new"]}
scoreboard players set #sat vn4 0
execute on target store success score #sat vn4 run ride @s mount @e[type=minecraft:armor_stand,tag=vn_seat_new,limit=1,sort=nearest]
execute if score #sat vn4 matches 1 on target run title @s actionbar {"text":"Bạn đang ngồi · nhấn Shift để đứng dậy","color":"gray"}
tag @e[type=minecraft:armor_stand,tag=vn_seat_new] remove vn_seat_new
