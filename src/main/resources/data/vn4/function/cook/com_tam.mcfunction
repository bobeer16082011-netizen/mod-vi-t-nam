execute store result score #r0 vn4 run clear @s minecraft:flow_pottery_sherd[minecraft:custom_data~{vietnam:"gao_nep"}] 0
execute store result score #r1 vn4 run clear @s #vn4:heo_chin 0
execute store result score #r2 vn4 run clear @s minecraft:skull_pottery_sherd[minecraft:custom_data~{vietnam:"nuoc_mam"}] 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 gạo nếp, 1 thịt lợn nướng (hoặc đồ mod bếp), 1 nước mắm"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"2 gạo nếp, 1 thịt lợn nướng (hoặc đồ mod bếp), 1 nước mắm"}
execute unless score #r2 vn4 matches 1.. run return run function vn4:cook/fail {need:"2 gạo nếp, 1 thịt lợn nướng (hoặc đồ mod bếp), 1 nước mắm"}
clear @s minecraft:flow_pottery_sherd[minecraft:custom_data~{vietnam:"gao_nep"}] 2
clear @s #vn4:heo_chin 1
clear @s minecraft:skull_pottery_sherd[minecraft:custom_data~{vietnam:"nuoc_mam"}] 1
function vn4:item/com_tam_song
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Cơm tấm sườn (chưa nấu)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Cơm tấm sườn (chưa nấu)!","color":"green","bold":false}]
