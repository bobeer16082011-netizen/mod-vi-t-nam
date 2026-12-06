$data modify storage vn4:ui msg set value '{"text":"Chưa đủ nguyên liệu! Cần: $(need)","color":"red"}'
$tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Chưa đủ nguyên liệu! Cần: $(need)","color":"white","bold":false}]
playsound minecraft:entity.villager.no player @s ~ ~ ~ 1 1
