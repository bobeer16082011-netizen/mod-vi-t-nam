execute store result score #r0 vn4 run clear @s minecraft:bamboo_planks 0
execute store result score #r1 vn4 run clear @s minecraft:stick 0
execute unless score #r0 vn4 matches 6.. run return run function vn4:cook/fail {need:"6 ván tre, 2 que gỗ"}
execute unless score #r1 vn4 matches 2.. run return run function vn4:cook/fail {need:"6 ván tre, 2 que gỗ"}
clear @s minecraft:bamboo_planks 6
clear @s minecraft:stick 2
function vn4:item/bo_ban_ghe
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Bộ bàn ghế đẩu!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Bộ bàn ghế đẩu!","color":"green","bold":false}]
