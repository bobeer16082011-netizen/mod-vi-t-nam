execute unless entity @e[type=minecraft:interaction,tag=vn_odo,distance=..12] run return run function vn4:shop/far {who:"Ông đồ"}
execute store result score #r0 vn4 run clear @s minecraft:paper 0
execute store result score #r1 vn4 run clear @s minecraft:ink_sac 0
execute unless score #r0 vn4 matches 2.. run return run function vn4:shop/lack {need:"2 giấy + 1 túi mực"}
execute unless score #r1 vn4 matches 1.. run return run function vn4:shop/lack {need:"2 giấy + 1 túi mực"}
clear @s minecraft:paper 2
clear @s minecraft:ink_sac 1
function vn4:item/cau_doi
playsound minecraft:entity.villager.trade player @s ~ ~ ~ 1 1
data modify storage vn4:ui msg set value '{"text":"Đã mua: Câu đối đỏ!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã mua: Câu đối đỏ!","color":"green","bold":false}]
