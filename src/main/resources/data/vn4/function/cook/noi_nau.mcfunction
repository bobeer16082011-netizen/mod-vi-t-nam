execute store result score #r0 vn4 run clear @s minecraft:iron_ingot 0
execute unless score #r0 vn4 matches 3.. run return run function vn4:cook/fail {need:"3 thỏi sắt"}
clear @s minecraft:iron_ingot 3
function vn4:item/noi_nau
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Nồi nấu (để nấu món ăn)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Nồi nấu (để nấu món ăn)!","color":"green","bold":false}]
