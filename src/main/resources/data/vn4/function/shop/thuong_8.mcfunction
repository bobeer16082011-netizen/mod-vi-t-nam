execute unless entity @e[type=minecraft:interaction,tag=vn_thuong,distance=..12] run return run function vn4:shop/far {who:"Ông bán hàng"}
execute store result score #r0 vn4 run clear @s minecraft:emerald 0
execute unless score #r0 vn4 matches 3.. run return run function vn4:shop/lack {need:"3 ngọc lục bảo"}
clear @s minecraft:emerald 3
function vn4:item/bo_ban_ghe
playsound minecraft:entity.villager.trade player @s ~ ~ ~ 1 1
data modify storage vn4:ui msg set value '{"text":"Đã mua: Bộ bàn ghế đẩu!","color":"green"}'
tellraw @s [{"text":"[Việt Nam] ","color":"red","bold":true},{"text":"Đã mua: Bộ bàn ghế đẩu!","color":"green","bold":false}]
