execute store result score #r0 vn4 run clear @s #vn4:rau 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 dương xỉ / rau (hoặc đồ mod bếp)"}
clear @s #vn4:rau 2
function vn4:item/rau_thom
function vn4:item/rau_thom
function vn4:item/rau_thom
function vn4:item/rau_thom
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Rau thơm (x4)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Rau thơm (x4)!","color":"green","bold":false}]
