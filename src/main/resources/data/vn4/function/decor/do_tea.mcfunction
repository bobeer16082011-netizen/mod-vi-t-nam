execute if score @s vn4use matches 1.. run return run function vn4:decor/cool
effect give @s minecraft:regeneration 10 0
playsound minecraft:entity.generic.drink player @a ~ ~ ~ 1 1
particle minecraft:happy_villager ~ ~1 ~ 0.3 0.3 0.3 0 6 normal
scoreboard players set @s vn4use 20
title @s actionbar {"text":"Bạn nhấp ngụm trà nóng: hồi máu một lúc","color":"green"}
