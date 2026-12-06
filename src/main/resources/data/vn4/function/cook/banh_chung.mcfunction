execute store result score #r0 vn4 run clear @s minecraft:flow_pottery_sherd[minecraft:custom_data~{vietnam:"gao_nep"}] 0
execute store result score #r1 vn4 run clear @s minecraft:ward_armor_trim_smithing_template[minecraft:custom_data~{vietnam:"dau_xanh"}] 0
execute store result score #r2 vn4 run clear @s minecraft:wild_armor_trim_smithing_template[minecraft:custom_data~{vietnam:"la_dong"}] 0
execute unless score #r0 vn4 matches 3.. run return run function vn4:cook/fail {need:"3 gạo nếp, 2 đậu xanh, 2 lá dong"}
execute unless score #r1 vn4 matches 2.. run return run function vn4:cook/fail {need:"3 gạo nếp, 2 đậu xanh, 2 lá dong"}
execute unless score #r2 vn4 matches 2.. run return run function vn4:cook/fail {need:"3 gạo nếp, 2 đậu xanh, 2 lá dong"}
clear @s minecraft:flow_pottery_sherd[minecraft:custom_data~{vietnam:"gao_nep"}] 3
clear @s minecraft:ward_armor_trim_smithing_template[minecraft:custom_data~{vietnam:"dau_xanh"}] 2
clear @s minecraft:wild_armor_trim_smithing_template[minecraft:custom_data~{vietnam:"la_dong"}] 2
function vn4:item/banh_chung_song
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Bánh chưng (chưa nấu)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Bánh chưng (chưa nấu)!","color":"green","bold":false}]
