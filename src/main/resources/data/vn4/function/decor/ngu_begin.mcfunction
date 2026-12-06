tag @s add vn_ngu
scoreboard players set @s vn4sleep 0
scoreboard players add @s vn4dmg 0
scoreboard players operation @s vn4dmg0 = @s vn4dmg
effect give @s minecraft:blindness 3 0 true
title @s actionbar {"text":"Zzz... đang ngủ trên võng · nhấn Shift để dậy · điểm hồi sinh không đổi","color":"aqua"}
playsound minecraft:block.wool.place player @a ~ ~ ~ 0.8 0.8
