execute store result score #r0 vn4 run clear @s minecraft:paper 0
execute store result score #r1 vn4 run clear @s minecraft:torch 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 giấy, 1 đuốc"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"2 giấy, 1 đuốc"}
clear @s minecraft:paper 2
clear @s minecraft:torch 1
function vn4:item/long_den
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Lồng đèn Trung Thu!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Lồng đèn Trung Thu!","color":"green","bold":false}]
