execute store result score #r0 vn4 run clear @s minecraft:white_wool 0
execute store result score #r1 vn4 run clear @s minecraft:quartz 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 len trắng, 1 thạch anh"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"2 len trắng, 1 thạch anh"}
clear @s minecraft:white_wool 2
clear @s minecraft:quartz 1
function vn4:item/tho_ngoc
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Thỏ ngọc!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Thỏ ngọc!","color":"green","bold":false}]
