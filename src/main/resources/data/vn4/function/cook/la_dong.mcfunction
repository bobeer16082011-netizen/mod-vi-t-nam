execute store result score #r0 vn4 run clear @s #vn4:la 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 lá súng / lá rau (hoặc đồ mod bếp)"}
clear @s #vn4:la 2
function vn4:item/la_dong
function vn4:item/la_dong
function vn4:item/la_dong
function vn4:item/la_dong
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Lá dong (x4)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Lá dong (x4)!","color":"green","bold":false}]
