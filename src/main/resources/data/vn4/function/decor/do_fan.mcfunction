execute if score @s vn4use matches 1.. run return run function vn4:decor/cool
playsound minecraft:entity.bat.takeoff player @a ~ ~ ~ 0.5 1.4
particle minecraft:cloud ~ ~1 ~ 0.4 0.2 0.4 0.02 5 normal
scoreboard players set @s vn4use 5
title @s actionbar {"text":"Bạn phe phẩy quạt nan: mát rượi","color":"aqua"}
