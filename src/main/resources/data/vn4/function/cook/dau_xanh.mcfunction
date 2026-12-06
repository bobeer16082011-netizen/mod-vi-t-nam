execute store result score #r0 vn4 run clear @s minecraft:melon_seeds 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 hạt dưa hấu"}
clear @s minecraft:melon_seeds 2
function vn4:item/dau_xanh
function vn4:item/dau_xanh
function vn4:item/dau_xanh
function vn4:item/dau_xanh
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Đậu xanh (x4)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Đậu xanh (x4)!","color":"green","bold":false}]
