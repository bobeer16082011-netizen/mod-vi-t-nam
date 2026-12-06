execute if score @s vn4hitc matches 1.. run return 0
scoreboard players set @s vn4hitc 8
data modify entity @s Health set value 20f
function vn4:hit/count
execute if score @s vn4hit >= #need vn4 run return run function vn4:table/pick_v
playsound minecraft:block.wood.hit block @a ~ ~ ~ 0.9 0.9
particle minecraft:block{block_state:"minecraft:oak_planks"} ~ ~0.6 ~ 0.25 0.3 0.25 0.05 8 normal
execute on attacker run title @s actionbar [{"text":"Đập... ","color":"gold"},{"score":{"name":"#cur","objective":"vn4"},"color":"yellow"},{"text":"/","color":"gray"},{"score":{"name":"#need","objective":"vn4"},"color":"yellow"}]
