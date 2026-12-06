execute store result score #r0 vn4 run clear @s #vn4:heo_song 0
execute store result score #r1 vn4 run clear @s minecraft:wild_armor_trim_smithing_template[minecraft:custom_data~{vietnam:"la_dong"}] 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 thịt lợn sống (hoặc đồ mod bếp), 2 lá dong"}
execute unless score #r1 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 thịt lợn sống (hoặc đồ mod bếp), 2 lá dong"}
clear @s #vn4:heo_song 2
clear @s minecraft:wild_armor_trim_smithing_template[minecraft:custom_data~{vietnam:"la_dong"}] 2
function vn4:item/gio_cha_song
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Giò chả (chưa nấu)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Giò chả (chưa nấu)!","color":"green","bold":false}]
