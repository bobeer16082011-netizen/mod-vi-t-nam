execute store result score #r0 vn4 run clear @s #vn4:bot 0
execute store result score #r1 vn4 run clear @s minecraft:bone_meal 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 lúa mì / bột (hoặc đồ mod bếp), 1 bột xương"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"2 lúa mì / bột (hoặc đồ mod bếp), 1 bột xương"}
clear @s #vn4:bot 2
clear @s minecraft:bone_meal 1
function vn4:item/bot_gao
function vn4:item/bot_gao
function vn4:item/bot_gao
function vn4:item/bot_gao
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Bột gạo (x4)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Bột gạo (x4)!","color":"green","bold":false}]
