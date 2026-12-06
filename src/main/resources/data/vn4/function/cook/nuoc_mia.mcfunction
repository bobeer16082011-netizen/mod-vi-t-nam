execute store result score #r0 vn4 run clear @s minecraft:glass_bottle 0
execute store result score #r1 vn4 run clear @s minecraft:sugar_cane 0
execute unless score #r0 vn4 matches 1.. run return run function vn4:cook/fail {need:"1 chai thủy tinh, 2 mía"}
execute unless score #r1 vn4 matches 2.. run return run function vn4:cook/fail {need:"1 chai thủy tinh, 2 mía"}
clear @s minecraft:glass_bottle 1
clear @s minecraft:sugar_cane 2
function vn4:item/nuoc_mia_song
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Nước mía (chưa nấu)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Nước mía (chưa nấu)!","color":"green","bold":false}]
