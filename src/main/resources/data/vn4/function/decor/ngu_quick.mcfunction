scoreboard players set #rd vn4 0
execute on vehicle if entity @s[type=minecraft:item_display,tag=vn_seat] run scoreboard players set #rd vn4 1
execute if score #rd vn4 matches 0 run function vn4:decor/ngu_up
