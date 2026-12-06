particle minecraft:happy_villager ~ ~1 ~ 3 1 3 0 6 normal @s
effect clear @s minecraft:poison
execute if score #bugs vn4 matches 1 run kill @e[type=minecraft:silverfish,distance=..24]
execute if score #bugs vn4 matches 1 run kill @e[type=minecraft:cave_spider,distance=..24]
