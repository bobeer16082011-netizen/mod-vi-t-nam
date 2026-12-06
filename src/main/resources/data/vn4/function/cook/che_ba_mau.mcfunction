execute store result score #r0 vn4 run clear @s minecraft:ward_armor_trim_smithing_template[minecraft:custom_data~{vietnam:"dau_xanh"}] 0
execute store result score #r1 vn4 run clear @s minecraft:beetroot 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 đậu xanh, 1 củ dền (đậu đỏ)"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"2 đậu xanh, 1 củ dền (đậu đỏ)"}
clear @s minecraft:ward_armor_trim_smithing_template[minecraft:custom_data~{vietnam:"dau_xanh"}] 2
clear @s minecraft:beetroot 1
function vn4:item/che_ba_mau_song
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Chè ba màu (chưa nấu)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Chè ba màu (chưa nấu)!","color":"green","bold":false}]
