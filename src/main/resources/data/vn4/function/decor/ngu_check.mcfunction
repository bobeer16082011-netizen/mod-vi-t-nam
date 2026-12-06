scoreboard players set #rd vn4 0
execute on vehicle if entity @s[type=minecraft:item_display,tag=vn_seat] run scoreboard players set #rd vn4 1
execute if score #rd vn4 matches 0 run return run function vn4:decor/ngu_up
execute unless score #vtod vn4 matches 12542..23459 run return run function vn4:decor/ngu_morning
execute unless score @s vn4dmg = @s vn4dmg0 run return run function vn4:decor/ngu_hurt
scoreboard players add @s vn4sleep 1
effect give @s minecraft:blindness 3 0 true
title @s actionbar {"text":"Zzz... đang ngủ trên võng · nhấn Shift để dậy · điểm hồi sinh không đổi","color":"aqua"}
