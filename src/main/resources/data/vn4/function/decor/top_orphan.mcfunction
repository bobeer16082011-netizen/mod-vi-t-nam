execute if entity @s[tag=vn_lit] if block ~ ~1 ~ minecraft:light run setblock ~ ~1 ~ minecraft:air
execute if entity @s[tag=vn_lit] run kill @e[type=minecraft:item_display,tag=vn_fire,distance=..0.6,limit=1,sort=nearest]
execute positioned ~ ~0.5 ~ run kill @e[type=minecraft:item_display,tag=vn_top_d,distance=..0.6,limit=1,sort=nearest]
kill @s
