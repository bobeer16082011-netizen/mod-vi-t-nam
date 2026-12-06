execute store result score #r0 vn4 run clear @s minecraft:bamboo 0
execute unless score #r0 vn4 matches 4.. run return run function vn4:cook/fail {need:"4 tre"}
clear @s minecraft:bamboo 4
function vn4:item/ro_tre
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Rổ tre!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Rổ tre!","color":"green","bold":false}]
