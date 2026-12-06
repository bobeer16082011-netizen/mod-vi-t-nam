execute store result score #r0 vn4 run clear @s minecraft:guster_pottery_sherd[minecraft:custom_data~{vietnam:"bot_gao"}] 0
execute store result score #r1 vn4 run clear @s minecraft:ward_armor_trim_smithing_template[minecraft:custom_data~{vietnam:"dau_xanh"}] 0
execute store result score #r2 vn4 run clear @s minecraft:sugar 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 bột gạo, 2 đậu xanh, 1 đường"}
execute unless score #r1 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 bột gạo, 2 đậu xanh, 1 đường"}
execute unless score #r2 vn4 matches 1.. run return run function vn4:cook/fail {need:"2 bột gạo, 2 đậu xanh, 1 đường"}
clear @s minecraft:guster_pottery_sherd[minecraft:custom_data~{vietnam:"bot_gao"}] 2
clear @s minecraft:ward_armor_trim_smithing_template[minecraft:custom_data~{vietnam:"dau_xanh"}] 2
clear @s minecraft:sugar 1
function vn4:item/banh_trung_thu_song
function vn4:item/banh_trung_thu_song
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Bánh Trung Thu (chưa nấu) (x2)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Bánh Trung Thu (chưa nấu) (x2)!","color":"green","bold":false}]
