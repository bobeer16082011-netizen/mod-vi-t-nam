execute store result score #r0 vn4 run clear @s minecraft:bamboo 0
execute unless score #r0 vn4 matches 3.. run return run function vn4:cook/fail {need:"3 tre"}
clear @s minecraft:bamboo 3
function vn4:item/non_la
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Nón lá!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Nón lá!","color":"green","bold":false}]
