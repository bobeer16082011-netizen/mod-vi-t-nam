scoreboard players set #g vn4 1
execute if block ~ ~-1 ~ #minecraft:replaceable run scoreboard players set #g vn4 0
execute if block ~ ~-1 ~ #minecraft:leaves run scoreboard players set #g vn4 0
execute if block ~ ~-1 ~ minecraft:cactus run scoreboard players set #g vn4 0
execute if block ~ ~-1 ~ minecraft:magma_block run scoreboard players set #g vn4 0
execute if block ~ ~-1 ~ minecraft:snow run scoreboard players set #g vn4 1
execute if block ~ ~ ~ minecraft:water run scoreboard players set #g vn4 0
execute if block ~ ~ ~ minecraft:lava run scoreboard players set #g vn4 0
execute unless block ~ ~1 ~ minecraft:air run scoreboard players set #g vn4 0
execute if score #g vn4 matches 1 if score #kind vn4 matches 1 run function vn4:odo/make
execute if score #g vn4 matches 1 if score #kind vn4 matches 2 run function vn4:thuong/make
execute if score #g vn4 matches 1 if score #kind vn4 matches 3 run function vn4:lan/make
