execute store result score #r0 vn4 run clear @s minecraft:flow_pottery_sherd[minecraft:custom_data~{vietnam:"gao_nep"}] 0
execute store result score #r1 vn4 run clear @s minecraft:wild_armor_trim_smithing_template[minecraft:custom_data~{vietnam:"la_dong"}] 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 gạo nếp, 1 lá dong"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"2 gạo nếp, 1 lá dong"}
clear @s minecraft:flow_pottery_sherd[minecraft:custom_data~{vietnam:"gao_nep"}] 2
clear @s minecraft:wild_armor_trim_smithing_template[minecraft:custom_data~{vietnam:"la_dong"}] 1
function vn4:item/banh_tro_song
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Bánh tro (chưa nấu)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Bánh tro (chưa nấu)!","color":"green","bold":false}]
