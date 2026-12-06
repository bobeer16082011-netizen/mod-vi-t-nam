execute if score @s vn4use matches 1.. run return run function vn4:decor/cool
effect give @s minecraft:luck 300 0
playsound minecraft:block.note_block.chime player @a ~ ~ ~ 1 0.8
particle minecraft:end_rod ~ ~1.2 ~ 0.3 0.3 0.3 0.01 8 normal
scoreboard players set @s vn4use 60
title @s actionbar {"text":"Bạn thắp nén hương cầu may: được Vận may 5 phút","color":"gold"}
