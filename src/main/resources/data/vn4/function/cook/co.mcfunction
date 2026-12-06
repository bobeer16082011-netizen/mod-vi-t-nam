execute store result score #r0 vn4 run clear @s minecraft:red_wool 0
execute store result score #r1 vn4 run clear @s minecraft:stick 0
execute unless score #r0 vn4 matches 1.. run return run function vn4:cook/fail {need:"1 len đỏ, 1 que gỗ"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"1 len đỏ, 1 que gỗ"}
clear @s minecraft:red_wool 1
clear @s minecraft:stick 1
function vn4:item/co
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Cờ đỏ sao vàng!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Cờ đỏ sao vàng!","color":"green","bold":false}]
