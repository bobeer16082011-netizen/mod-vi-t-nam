execute if score @s vn4use matches 1.. run return run function vn4:decor/cool
effect give @s minecraft:saturation 1 0
playsound minecraft:entity.generic.eat player @a ~ ~ ~ 1 1
scoreboard players set @s vn4use 90
title @s actionbar {"text":"Bạn ăn cơm với gia đình: no bụng","color":"yellow"}
