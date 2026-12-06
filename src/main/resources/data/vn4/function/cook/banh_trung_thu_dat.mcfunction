execute store result score #r0 vn4 run clear @s minecraft:clay_ball 0
execute store result score #r1 vn4 run clear @s minecraft:bowl 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 đất sét (nặn mô hình), 1 bát gỗ"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"2 đất sét (nặn mô hình), 1 bát gỗ"}
clear @s minecraft:clay_ball 2
clear @s minecraft:bowl 1
function vn4:item/banh_trung_thu_dat
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Bánh Trung Thu (trang trí)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Bánh Trung Thu (trang trí)!","color":"green","bold":false}]
