execute unless score #vs vn4 matches 0 run return run function vn4:cook/fail_season {name:"Bánh dày giò",mua:"Xuân"}
execute store result score #r0 vn4 run clear @s minecraft:flow_pottery_sherd[minecraft:custom_data~{vietnam:"gao_nep"}] 0
execute store result score #r1 vn4 run clear @s #vn4:heo_chin 0
execute unless score #r0 vn4 matches 3.. run return run function vn4:cook/fail {need:"3 gạo nếp, 1 thịt lợn nướng (hoặc đồ mod bếp)"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:cook/fail {need:"3 gạo nếp, 1 thịt lợn nướng (hoặc đồ mod bếp)"}
clear @s minecraft:flow_pottery_sherd[minecraft:custom_data~{vietnam:"gao_nep"}] 3
clear @s #vn4:heo_chin 1
function vn4:item/banh_day_song
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Bánh dày giò (chưa nấu)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Bánh dày giò (chưa nấu)!","color":"green","bold":false}]
