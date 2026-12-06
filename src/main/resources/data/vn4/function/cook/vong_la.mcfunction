execute store result score #r0 vn4 run clear @s minecraft:string 0
execute store result score #r1 vn4 run clear @s minecraft:green_dye 0
execute unless score #r0 vn4 matches 4.. run return run function vn4:cook/fail {need:"4 sợi dây, 1 thuốc nhuộm xanh lá"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"4 sợi dây, 1 thuốc nhuộm xanh lá"}
clear @s minecraft:string 4
clear @s minecraft:green_dye 1
function vn4:item/vong_la
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Võng xanh lá!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Võng xanh lá!","color":"green","bold":false}]
