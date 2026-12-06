execute store result score #r0 vn4 run clear @s minecraft:bread 0
execute store result score #r1 vn4 run clear @s #vn4:heo_chin 0
execute store result score #r2 vn4 run clear @s minecraft:snort_pottery_sherd[minecraft:custom_data~{vietnam:"rau_thom"}] 0
execute unless score #r0 vn4 matches 1.. run return run function vn4:cook/fail {need:"1 bánh mì (bread), 1 thịt lợn nướng (hoặc đồ mod bếp), 1 rau thơm"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"1 bánh mì (bread), 1 thịt lợn nướng (hoặc đồ mod bếp), 1 rau thơm"}
execute unless score #r2 vn4 matches 1.. run return run function vn4:cook/fail {need:"1 bánh mì (bread), 1 thịt lợn nướng (hoặc đồ mod bếp), 1 rau thơm"}
clear @s minecraft:bread 1
clear @s #vn4:heo_chin 1
clear @s minecraft:snort_pottery_sherd[minecraft:custom_data~{vietnam:"rau_thom"}] 1
function vn4:item/banh_mi_song
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Bánh mì (chưa nấu)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Bánh mì (chưa nấu)!","color":"green","bold":false}]
