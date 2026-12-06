execute store result score #r0 vn4 run clear @s minecraft:paper 0
execute store result score #r1 vn4 run clear @s minecraft:red_dye 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 giấy, 2 thuốc nhuộm đỏ"}
execute unless score #r1 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 giấy, 2 thuốc nhuộm đỏ"}
clear @s minecraft:paper 2
clear @s minecraft:red_dye 2
function vn4:item/cau_doi
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Câu đối đỏ!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Câu đối đỏ!","color":"green","bold":false}]
