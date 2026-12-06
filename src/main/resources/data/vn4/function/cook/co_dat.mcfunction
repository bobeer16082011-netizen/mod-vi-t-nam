execute store result score #r0 vn4 run clear @s minecraft:stick 0
execute store result score #r1 vn4 run clear @s minecraft:red_dye 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 que gỗ, 1 thuốc nhuộm đỏ"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"2 que gỗ, 1 thuốc nhuộm đỏ"}
clear @s minecraft:stick 2
clear @s minecraft:red_dye 1
function vn4:item/co_dat
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Cờ đỏ sao vàng (cắm)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Cờ đỏ sao vàng (cắm)!","color":"green","bold":false}]
