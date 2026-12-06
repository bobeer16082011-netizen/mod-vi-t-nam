execute store result score #r0 vn4 run clear @s minecraft:paper 0
execute store result score #r1 vn4 run clear @s minecraft:gunpowder 0
execute unless score #r0 vn4 matches 1.. run return run function vn4:cook/fail {need:"1 giấy, 1 thuốc súng"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"1 giấy, 1 thuốc súng"}
clear @s minecraft:paper 1
clear @s minecraft:gunpowder 1
function vn4:item/phao_hoa
function vn4:item/phao_hoa
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Pháo hoa Tết (x2)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Pháo hoa Tết (x2)!","color":"green","bold":false}]
