execute if entity @s[tag=vn_lit] if block ~ ~1 ~ minecraft:light run setblock ~ ~1 ~ minecraft:air
execute if entity @s[tag=vn_lit] run kill @e[type=minecraft:item_display,tag=vn_fire,distance=..0.6,limit=1,sort=nearest]
execute positioned ~ ~0.5 ~ run kill @e[type=minecraft:item_display,tag=vn_decor,tag=!vn_top_d,distance=..0.6,limit=1,sort=nearest]
execute positioned ~-0.4 ~-0.1 ~-0.4 run kill @e[type=minecraft:item_display,tag=vn_seat,dx=0.8,dy=1.4,dz=0.8]
execute if entity @s[tag=vn_t_bo_ban_ghe] run function vn4:decor/kill_stool_seats
kill @s
