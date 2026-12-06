scoreboard players set #want vn4 0
execute if score #odo vn4 matches 1 run scoreboard players set #want vn4 1
execute if score #fest vn4 matches 1 run scoreboard players set #want vn4 1
execute if score #fest vn4 matches 5 run scoreboard players set #want vn4 1
execute if score #odo vn4 matches 2 if score #vtod vn4 matches 1000..11999 run scoreboard players set #want vn4 1
execute if score #want vn4 matches 1 as @a[gamemode=!spectator] at @s if dimension minecraft:overworld unless entity @e[tag=vn_odo,distance=..96] run function vn4:odo/arrive_try
execute if score #odo vn4 matches 2 if score #vtod vn4 matches 12000..23999 if entity @e[tag=vn_odo] run function vn4:odo/leave_all
execute as @e[tag=vn_odo_d] at @s unless entity @e[tag=vn_odo,distance=..4] run kill @s
function vn4:thuong/second
