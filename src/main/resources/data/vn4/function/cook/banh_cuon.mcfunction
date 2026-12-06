execute store result score #r0 vn4 run clear @s minecraft:guster_pottery_sherd[minecraft:custom_data~{vietnam:"bot_gao"}] 0
execute store result score #r1 vn4 run clear @s minecraft:brown_mushroom 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 bột gạo, 1 nấm nâu (mộc nhĩ)"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"2 bột gạo, 1 nấm nâu (mộc nhĩ)"}
clear @s minecraft:guster_pottery_sherd[minecraft:custom_data~{vietnam:"bot_gao"}] 2
clear @s minecraft:brown_mushroom 1
function vn4:item/banh_cuon_song
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Bánh cuốn (chưa nấu)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Bánh cuốn (chưa nấu)!","color":"green","bold":false}]
