execute store result score #r0 vn4 run clear @s minecraft:scrape_pottery_sherd[minecraft:custom_data~{vietnam:"banh_trang"}] 0
execute store result score #r1 vn4 run clear @s #vn4:heo_song 0
execute store result score #r2 vn4 run clear @s minecraft:snort_pottery_sherd[minecraft:custom_data~{vietnam:"rau_thom"}] 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 bánh tráng, 1 thịt lợn sống (hoặc đồ mod bếp), 1 rau thơm"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"2 bánh tráng, 1 thịt lợn sống (hoặc đồ mod bếp), 1 rau thơm"}
execute unless score #r2 vn4 matches 1.. run return run function vn4:cook/fail {need:"2 bánh tráng, 1 thịt lợn sống (hoặc đồ mod bếp), 1 rau thơm"}
clear @s minecraft:scrape_pottery_sherd[minecraft:custom_data~{vietnam:"banh_trang"}] 2
clear @s #vn4:heo_song 1
clear @s minecraft:snort_pottery_sherd[minecraft:custom_data~{vietnam:"rau_thom"}] 1
function vn4:item/nem_ran_song
function vn4:item/nem_ran_song
function vn4:item/nem_ran_song
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Nem rán (chưa nấu) (x3)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Nem rán (chưa nấu) (x3)!","color":"green","bold":false}]
