execute store result score #r0 vn4 run clear @s minecraft:dark_oak_planks 0
execute store result score #r1 vn4 run clear @s minecraft:gold_ingot 0
execute unless score #r0 vn4 matches 6.. run return run function vn4:cook/fail {need:"6 ván gỗ sồi đen, 1 thỏi vàng"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"6 ván gỗ sồi đen, 1 thỏi vàng"}
clear @s minecraft:dark_oak_planks 6
clear @s minecraft:gold_ingot 1
function vn4:item/ban_tho
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Bàn thờ!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Bàn thờ!","color":"green","bold":false}]
