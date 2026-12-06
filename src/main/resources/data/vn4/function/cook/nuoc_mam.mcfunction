execute store result score #r0 vn4 run clear @s #vn4:ca_song 0
execute store result score #r1 vn4 run clear @s minecraft:glass_bottle 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 cá sống (hoặc đồ mod bếp), 1 chai thủy tinh"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"2 cá sống (hoặc đồ mod bếp), 1 chai thủy tinh"}
clear @s #vn4:ca_song 2
clear @s minecraft:glass_bottle 1
function vn4:item/nuoc_mam
function vn4:item/nuoc_mam
function vn4:item/nuoc_mam
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Nước mắm (x3)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Nước mắm (x3)!","color":"green","bold":false}]
