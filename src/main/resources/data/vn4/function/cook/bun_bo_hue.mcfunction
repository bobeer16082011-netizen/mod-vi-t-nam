execute store result score #r0 vn4 run clear @s minecraft:prize_pottery_sherd[minecraft:custom_data~{vietnam:"soi_bun"}] 0
execute store result score #r1 vn4 run clear @s #vn4:bo_chin 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 sợi bún, 2 thịt bò nướng (hoặc đồ mod bếp)"}
execute unless score #r1 vn4 matches 2.. run return run function vn4:cook/fail {need:"2 sợi bún, 2 thịt bò nướng (hoặc đồ mod bếp)"}
clear @s minecraft:prize_pottery_sherd[minecraft:custom_data~{vietnam:"soi_bun"}] 2
clear @s #vn4:bo_chin 2
function vn4:item/bun_bo_hue_song
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Bún bò Huế (chưa nấu)!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Bún bò Huế (chưa nấu)!","color":"green","bold":false}]
