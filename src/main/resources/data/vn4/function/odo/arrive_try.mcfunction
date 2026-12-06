scoreboard players set #kind vn4 1
execute store result score #q vn4 run random value 1..100
scoreboard players set #outdoor vn4 0
execute if score #q vn4 matches ..35 positioned over motion_blocking_no_leaves positioned ~-20 ~-3 ~-20 if entity @s[dx=40,dy=300,dz=40] run scoreboard players set #outdoor vn4 1
execute if score #outdoor vn4 matches 1 run function vn4:odo/arrive
