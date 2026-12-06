data remove entity @s attack
playsound minecraft:block.wood.hit block @a ~ ~ ~ 0.9 0.9
particle minecraft:block{block_state:"minecraft:oak_planks"} ~ ~0.6 ~ 0.25 0.3 0.25 0.05 8 normal
execute on attacker run title @s actionbar [{"text":"Đập... ","color":"gold"},{"score":{"name":"#cur","objective":"vn4"},"color":"yellow"},{"text":"/","color":"gray"},{"score":{"name":"#need","objective":"vn4"},"color":"yellow"},{"text":"  (rìu/cuốc: 2 lần, dụng cụ khác: 3, tay không: 5)","color":"gray"}]
