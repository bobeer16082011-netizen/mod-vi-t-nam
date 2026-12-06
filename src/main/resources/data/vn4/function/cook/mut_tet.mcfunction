execute store result score #r0 vn4 run clear @s minecraft:sugar 0
execute store result score #r1 vn4 run clear @s minecraft:sweet_berries 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 đường, 2 quả mọng ngọt"}
execute unless score #r1 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 đường, 2 quả mọng ngọt"}
clear @s minecraft:sugar 2
clear @s minecraft:sweet_berries 2
function vn4:item/mut_tet_song
function vn4:item/mut_tet_song
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Mứt Tết (chưa nấu) (x2)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Mứt Tết (chưa nấu) (x2)!","color":"green","bold":false}]
