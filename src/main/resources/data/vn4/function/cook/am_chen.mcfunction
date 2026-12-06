execute store result score #r0 vn4 run clear @s minecraft:clay_ball 0
execute store result score #r1 vn4 run clear @s minecraft:bowl 0
execute unless score #r0 vn4 matches 3.. run return run function vn4:cook/fail {need:"3 đất sét, 1 bát gỗ"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"3 đất sét, 1 bát gỗ"}
clear @s minecraft:clay_ball 3
clear @s minecraft:bowl 1
function vn4:item/am_chen
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Bộ ấm chén!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Bộ ấm chén!","color":"green","bold":false}]
