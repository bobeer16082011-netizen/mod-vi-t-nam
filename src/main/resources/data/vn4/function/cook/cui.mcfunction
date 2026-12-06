execute store result score #r0 vn4 run clear @s minecraft:stick 0
execute unless score #r0 vn4 matches 8.. run return run function vn4:cook/fail {need:"8 que gỗ"}
clear @s minecraft:stick 8
function vn4:item/cui
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Bó củi!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Bó củi!","color":"green","bold":false}]
