execute store result score #r0 vn4 run clear @s minecraft:bamboo_planks 0
execute unless score #r0 vn4 matches 3.. run return run function vn4:cook/fail {need:"3 ván tre"}
clear @s minecraft:bamboo_planks 3
function vn4:item/ghe_dau
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Ghế đẩu!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Ghế đẩu!","color":"green","bold":false}]
