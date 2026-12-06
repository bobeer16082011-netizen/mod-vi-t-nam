execute store result score #r0 vn4 run clear @s #vn4:heo_chin 0
execute store result score #r1 vn4 run clear @s minecraft:bone 0
execute unless score #r0 vn4 matches 1.. run return run function vn4:cook/fail {need:"1 thịt lợn nướng (hoặc đồ mod bếp), 2 xương (nấu đông)"}
execute unless score #r1 vn4 matches 2.. run return run function vn4:cook/fail {need:"1 thịt lợn nướng (hoặc đồ mod bếp), 2 xương (nấu đông)"}
clear @s #vn4:heo_chin 1
clear @s minecraft:bone 2
function vn4:item/thit_dong_song
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Thịt đông (chưa nấu)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Thịt đông (chưa nấu)!","color":"green","bold":false}]
