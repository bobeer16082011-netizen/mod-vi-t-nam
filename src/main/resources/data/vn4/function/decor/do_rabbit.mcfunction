execute if score @s vn4use matches 1.. run return run function vn4:decor/cool
effect give @s minecraft:jump_boost 20 1
playsound minecraft:entity.rabbit.ambient player @a ~ ~ ~ 1 1.4
particle minecraft:heart ~ ~1.6 ~ 0.3 0.3 0.3 0 5 normal
scoreboard players set @s vn4use 30
title @s actionbar {"text":"Thỏ ngọc chúc bạn nhảy cao, may mắn đêm rằm: Nhảy cao 20 giây","color":"light_purple"}
