execute positioned ~0.8 ~0.7 ~0 run summon minecraft:marker ~ ~ ~ {Tags:["vn_cand"]}
execute positioned ~-0.8 ~0.7 ~0 run summon minecraft:marker ~ ~ ~ {Tags:["vn_cand"]}
execute positioned ~0 ~0.7 ~0.8 run summon minecraft:marker ~ ~ ~ {Tags:["vn_cand"]}
execute positioned ~0 ~0.7 ~-0.8 run summon minecraft:marker ~ ~ ~ {Tags:["vn_cand"]}
execute as @e[type=minecraft:marker,tag=vn_cand] at @s if entity @e[type=minecraft:armor_stand,tag=vn_seat,distance=..0.3] run kill @s
execute unless entity @e[type=minecraft:marker,tag=vn_cand] run return run function vn4:decor/occupied
execute on target at @s run tag @e[type=minecraft:marker,tag=vn_cand,sort=nearest,limit=1] add vn_pick
execute unless entity @e[type=minecraft:marker,tag=vn_pick] run tag @e[type=minecraft:marker,tag=vn_cand,limit=1] add vn_pick
execute at @e[type=minecraft:marker,tag=vn_pick,limit=1] run summon minecraft:armor_stand ~ ~ ~ {Marker:1b,Invisible:1b,NoGravity:1b,Silent:1b,Invulnerable:1b,Tags:["vn_seat","vn_seat_new"]}
kill @e[type=minecraft:marker,tag=vn_cand]
scoreboard players set #sat vn4 0
execute on target store success score #sat vn4 run ride @s mount @e[type=minecraft:armor_stand,tag=vn_seat_new,limit=1,sort=nearest]
execute if score #sat vn4 matches 1 on target run title @s actionbar {"text":"Bạn đang ngồi ghế đẩu · nhấn Shift để đứng dậy","color":"gray"}
tag @e[type=minecraft:armor_stand,tag=vn_seat_new] remove vn_seat_new
