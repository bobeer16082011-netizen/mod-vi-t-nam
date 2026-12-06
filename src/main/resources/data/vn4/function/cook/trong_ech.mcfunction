execute store result score #r0 vn4 run clear @s minecraft:copper_ingot 0
execute store result score #r1 vn4 run clear @s minecraft:leather 0
execute unless score #r0 vn4 matches 3.. run return run function vn4:cook/fail {need:"3 thỏi đồng, 2 da"}
execute unless score #r1 vn4 matches 2.. run return run function vn4:cook/fail {need:"3 thỏi đồng, 2 da"}
clear @s minecraft:copper_ingot 3
clear @s minecraft:leather 2
function vn4:item/trong_ech
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Trống ếch!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Trống ếch!","color":"green","bold":false}]
