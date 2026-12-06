execute as @e[type=minecraft:item_display,tag=vn_tablev_d] at @s positioned ~ ~-0.5 ~ unless entity @e[type=minecraft:villager,tag=vn_tablev,distance=..0.8] run function vn4:table/lost
execute as @e[type=minecraft:villager,tag=vn_tablev] at @s positioned ~ ~0.5 ~ unless entity @e[type=minecraft:item_display,tag=vn_tablev_d,distance=..0.8] run kill @s
