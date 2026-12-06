execute store result score #r0 vn4 run clear @s minecraft:clay_ball 0
execute unless score #r0 vn4 matches 4.. run return run function vn4:cook/fail {need:"4 đất sét"}
clear @s minecraft:clay_ball 4
function vn4:item/noi_dat
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Nồi đất!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Nồi đất!","color":"green","bold":false}]
