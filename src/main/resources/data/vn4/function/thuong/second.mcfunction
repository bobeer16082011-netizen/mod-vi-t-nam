execute if score #thuong vn4 matches 1 if score #vtod vn4 matches 1000..11999 as @a[gamemode=!spectator] at @s if dimension minecraft:overworld unless entity @e[tag=vn_thuong,distance=..96] run function vn4:thuong/arrive_try
execute if score #thuong vn4 matches 1 if score #vtod vn4 matches 12000..23999 if entity @e[tag=vn_thuong] run function vn4:thuong/leave_all
execute as @e[tag=vn_thuong_d] at @s unless entity @e[tag=vn_thuong,distance=..4] run kill @s
