execute store result score #r0 vn4 run clear @s minecraft:apple 0
execute store result score #r1 vn4 run clear @s minecraft:melon_slice 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 táo, 3 dưa hấu"}
execute unless score #r1 vn4 matches 3.. run return run function vn4:cook/fail {need:"2 táo, 3 dưa hấu"}
clear @s minecraft:apple 2
clear @s minecraft:melon_slice 3
function vn4:item/mam_ngu_qua
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Mâm ngũ quả!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Mâm ngũ quả!","color":"green","bold":false}]
