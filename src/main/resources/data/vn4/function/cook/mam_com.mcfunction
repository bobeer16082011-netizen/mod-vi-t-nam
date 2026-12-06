execute store result score #r0 vn4 run clear @s minecraft:bamboo_planks 0
execute store result score #r1 vn4 run clear @s minecraft:bowl 0
execute unless score #r0 vn4 matches 3.. run return run function vn4:cook/fail {need:"3 ván tre, 1 bát gỗ"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"3 ván tre, 1 bát gỗ"}
clear @s minecraft:bamboo_planks 3
clear @s minecraft:bowl 1
function vn4:item/mam_com
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Mâm cơm!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Mâm cơm!","color":"green","bold":false}]
