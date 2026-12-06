execute store result score #r0 vn4 run clear @s minecraft:glass 0
execute store result score #r1 vn4 run clear @s minecraft:iron_nugget 0
execute unless score #r0 vn4 matches 1.. run return run function vn4:cook/fail {need:"1 kính, 3 mảnh sắt"}
execute unless score #r1 vn4 matches 3.. run return run function vn4:cook/fail {need:"1 kính, 3 mảnh sắt"}
clear @s minecraft:glass 1
clear @s minecraft:iron_nugget 3
function vn4:item/den_dau
playsound minecraft:block.brewing_stand.brew player @s ~ ~ ~ 1 1.2
data modify storage vn4:ui msg set value '{"text":"Đã chế tạo: Đèn dầu!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã chế tạo: Đèn dầu!","color":"green","bold":false}]
