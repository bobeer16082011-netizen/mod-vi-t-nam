execute if score #lancool vn4 matches 1.. run scoreboard players remove #lancool vn4 1
scoreboard players set #lwant vn4 0
execute if score #fest vn4 matches 1 if score #vtod vn4 matches 1000..11999 run scoreboard players set #lwant vn4 1
execute if score #fest vn4 matches 3 if score #vtod vn4 matches 12000..18000 run scoreboard players set #lwant vn4 1
execute if score #fest vn4 matches 5 if score #vtod vn4 matches 13000..23000 run scoreboard players set #lwant vn4 1
execute if score #lwant vn4 matches 1 unless score #lancool vn4 matches 1.. as @a[gamemode=!spectator] at @s if dimension minecraft:overworld unless entity @e[type=minecraft:interaction,tag=vn_lan,distance=..96] run function vn4:lan/arrive_try
execute as @e[type=minecraft:interaction,tag=vn_lan] at @s run function vn4:lan/tick1
execute as @e[tag=vn_lan_d] at @s unless entity @e[type=minecraft:interaction,tag=vn_lan,distance=..6] run kill @s
